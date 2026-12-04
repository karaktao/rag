import re
from datetime import date
from functools import lru_cache

from pydantic import ValidationError

from .config import Profile, Settings
from .corpus import load_corpus
from .coverage import gap, reference_gap, voltage_decision
from .guidance import basic_guidance
from .prompts import build_messages, build_passages
from .providers import Provider, make_provider
from .retrieval import Retriever
from .schemas import Answer, Claim, Draft, Evidence, GenerationError, Hit, Passage, PassageSelection

EVIDENCE_LIMIT = 3


def select_evidence(candidates: list[Hit]) -> list[Hit]:
    limit = max(EVIDENCE_LIMIT, sum(hit.method in ("exact", "related") for hit in candidates))
    return candidates[:limit]


@lru_cache(maxsize=8)
def get_retriever(profile: Profile, top_k: int) -> Retriever:
    return Retriever(load_corpus(profile), top_k)


def source_draft(passages: list[Passage]) -> Draft:
    return Draft(
        status="answered",
        claims=[Claim(text=item.text, evidence_ids=[item.evidence.id]) for item in passages],
        missing_information=[],
    )


def validate_output(raw: str, passages: list[Passage]) -> Draft:
    try:
        selection = PassageSelection.model_validate_json(raw)
    except ValidationError as error:
        raise GenerationError("The model returned an invalid source selection.") from error
    by_id = {item.id: item for item in passages}
    if set(selection.passage_ids) - by_id.keys():
        raise GenerationError("The model returned an unknown source passage identifier.")
    if not selection.passage_ids:
        return gap("The selected corpus did not supply enough evidence for the requested conclusion.")
    return source_draft([by_id[identifier] for identifier in dict.fromkeys(selection.passage_ids)])


def targeted_passages(question: str, passages: list[Passage]) -> list[Passage]:
    """Resolve narrow comparison and timing questions from complete source paragraphs."""
    query = question.lower()
    if re.search(r"technical (?:file|documentation)", query) and re.search(
        r"\b(?:how long|how many years|retention)\b", query
    ):
        return [
            passage for passage in passages
            if passage.evidence.clause.key == "02006L0042-20260530|Annex VII A"
            and passage.text.startswith("2. The technical file")
        ]
    if re.search(r"\barticle\s+5\s*\(1\)", query) or (
        re.search(r"\b(?:before|prior to)\b", query) and re.search(r"\b(?:placing|putting)\b", query)
    ):
        market = [
            passage for passage in passages
            if passage.evidence.clause.key == "02006L0042-20260530|Article 5"
            and passage.text.startswith("1. Before placing machinery")
        ]
        if market and not re.search(r"\bpartly completed\b", query):
            return market
    if re.search(r"\b(?:travell?ing|validation signal)\b", query) and re.search(
        r"\b(?:stop\w*|validation signal|1\.2\.4)\b", query
    ):
        travel = [passage for passage in passages
                  if passage.evidence.clause.key == "02006L0042-20260530|Annex I 3.3.3"]
        if "validation signal" in query:
            return [passage for passage in travel if passage.text.startswith(("Remote-controlled", "Section 1.2.4"))]
        if travel:
            exception = [passage for passage in travel if passage.text.startswith("Section 1.2.4")]
            general = [passage for passage in travel if not passage.text.startswith(("Section 1.2.4", "Remote-controlled"))]
            emergency = [
                passage for passage in passages
                if passage.evidence.clause.key == "02006L0042-20260530|Annex I 1.2.4.3"
                and passage.text.startswith(("Machinery must be fitted", "The following exceptions"))
            ]
            return [*exception, *general, *emergency]
    return []


class AnswerService:
    def __init__(self, settings: Settings, provider: Provider | None = None):
        self.retriever = get_retriever(settings.profile, settings.top_k)
        self.settings = settings
        self.provider = provider

    def answer(self, question: str, candidates: list[Hit] | None = None) -> Answer:
        question = question.strip()
        if not question or len(question) > 4000:
            raise ValueError("Enter a question of 1–4000 characters.")
        if message := basic_guidance(question):
            return Answer(Draft(status="guidance", claims=[], missing_information=[], message=message), [], [])
        today = date.today()
        if coverage := reference_gap(question, self.retriever.by_key.values(), today):
            return Answer(coverage, [], [])

        if candidates is None:
            candidates = self.retriever.retrieve(question)
        if not candidates:
            return Answer(gap("No matching provision was retrieved from the selected corpus."), [], [])
        evidence = [
            Evidence(f"S{index}", hit)
            for index, hit in enumerate(select_evidence(candidates), 1)
        ]
        if coverage := reference_gap(
            question, [item.clause for item in evidence], today, retrieved=True
        ):
            return Answer(coverage, candidates, evidence)
        if decision := voltage_decision(question, evidence):
            return Answer(decision, candidates, evidence)

        passages = build_passages(evidence)
        if matched := targeted_passages(question, passages):
            return Answer(source_draft(matched), candidates, evidence)

        provider = self.provider or make_provider(self.settings)
        messages = build_messages(question, passages)
        draft = validate_output(provider.generate(messages, [item.id for item in passages]), passages)
        return Answer(draft, candidates, evidence)
