import re
from dataclasses import dataclass

ACT = re.compile(
    r"(?<![\d/])(?:"
    r"(?P<label>directive|regulation|decision)\s+(?:\((?:eu|ec|eec)\)\s*)?"
    r"(?P<official>\d{2,4}\s*/\s*\d+(?:\s*/\s*(?:euratom|eec|ec|eu))?)"
    r"|(?P<number>\d{2,4}\s*/\s*\d+\s*/\s*(?:euratom|eec|ec|eu)|2023\s*/\s*1230|2006\s*/\s*42|2014\s*/\s*(?:30|35))"
    r"|(?P<standard>(?:en\s+)?iso\s+\d+(?:-\d+)*(?::\d{4})?))(?![\d/])",
    re.I,
)
ACT_NAMES = {
    "2006/42": "2006/42/EC",
    "2014/30": "2014/30/EU",
    "2014/35": "2014/35/EU",
    "2023/1230": "2023/1230",
}
ARTICLE = re.compile(r"(?<![a-z0-9])article\s+(\d+)(?:\s*\((\d+)\))?(?![a-z0-9])", re.I)
CLAUSE_REFERENCE = re.compile(
    r"(?<![a-z0-9])annex\s+[ivxlcdm]+(?:\s+(?:general principles|\d+(?:\.\d+)*(?:\.[a-z])?|[ab](?![a-z])))?"
    r"|§\s*\d+(?:\.\d+)+",
    re.I,
)


@dataclass(frozen=True)
class Reference:
    label: str
    act: str | None


def act_name(match: re.Match) -> str:
    if match["standard"]:
        return " ".join(match["standard"].upper().removeprefix("EN ").split())
    raw = re.sub(r"\s+", "", (match["official"] or match["number"]).upper())
    parts = raw.split("/")
    return ACT_NAMES.get("/".join(parts[:2]), raw) if len(parts) == 2 else raw


def requested_acts(question: str) -> set[str]:
    return {act_name(match) for match in ACT.finditer(question)}


def normalize_reference(text: str) -> str:
    text = re.sub(r"\b(annex\s+[ivxlcdm]+)(?:,\s*|\s+)point\s+(?=\d)", r"\1 ", text, flags=re.I)
    text = re.sub(r"\b(annex\s+[ivxlcdm]+)\s*,?\s*part\s+([a-z])\b", r"\1 \2", text, flags=re.I)
    text = re.sub(r"(?<=\d)\s+§\s*(?=\d)", " ", text)
    text = re.sub(r"(\bannex\s+[ivxlcdm]+)\s*§\s*(?=\d)", r"\1 ", text, flags=re.I)
    return " ".join(text.lower().split())


def associated_act(query: str, start: int, end: int, mentions: list[re.Match]) -> str | None:
    for following in mentions:
        if following.start() >= end and re.fullmatch(
            r"\s+(?:of|under|in|from|according to)\s+(?:the\s+)?", query[end:following.start()]
        ):
            return act_name(following)
    prior = [match for match in mentions if match.end() <= start]
    if prior and not re.search(r"[;!?]|\.\s", query[prior[-1].end():start]):
        return act_name(prior[-1])
    acts = {act_name(match) for match in mentions}
    return next(iter(acts)) if len(acts) == 1 else None


def explicit_references(query: str) -> list[Reference]:
    mentions = list(ACT.finditer(query))
    references = []
    for match in ARTICLE.finditer(query):
        labels = [f"article {match[1]}"]
        if match[2]:
            labels.append(f"({match[2]})")
        references.append(Reference("".join(labels), associated_act(query, *match.span(), mentions)))
    for match in CLAUSE_REFERENCE.finditer(query):
        label = match.group().strip()
        if label.startswith("§"):
            label = f"annex i {label[1:].strip()}"
        # An annex heading alone can refer to several indexed subdivisions.
        if len(label.split()) > 2:
            references.append(Reference(label, associated_act(query, *match.span(), mentions)))
    return references
