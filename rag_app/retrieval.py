import re

from llama_index.core.schema import TextNode
from llama_index.retrievers.bm25 import BM25Retriever

from .references import ACT, associated_act, normalize_reference, requested_acts
from .schemas import Clause, Hit

RELATED_PROVISIONS = {
    # Article 5(1)(b) explicitly refers to the technical-file provision.
    "02006L0042-20260530|Article 5": ("02006L0042-20260530|Annex VII A",),
    # Article 19(1) refers to the installation practices in Annex I point 2.
    "02014L0030-20260530|Article 19(1)": ("02014L0030-20260530|Annex I 2",),
    # Article 1 makes the voltage scope subject to Annex II exclusions.
    "02014L0035-20260530|Article 1": ("02014L0035-20260530|Annex II",),
    "02014L0035-20260530|Annex II": ("02014L0035-20260530|Article 1",),
}


class Retriever:
    def __init__(self, clauses: list[Clause], top_k: int):
        self.by_key = {clause.key: clause for clause in clauses}
        self.act_ids = {clause.act_id for clause in clauses}
        self.top_k = min(top_k, len(clauses))
        nodes = [
            TextNode(
                id_=clause.key,
                text="\n".join([clause.act_id, clause.clause_id, clause.title, *clause.context, clause.text]),
            )
            for clause in clauses
        ]
        self.bm25 = BM25Retriever.from_defaults(nodes=nodes, similarity_top_k=len(nodes))

    def retrieve(self, question: str) -> list[Hit]:
        query = normalize_reference(question)
        acts = requested_acts(question)
        act_mentions = list(ACT.finditer(query))
        hits = {}
        for clause in self.by_key.values():
            if acts and clause.act_id not in acts:
                continue
            references = [normalize_reference(clause.clause_id)]
            if clause.clause_id.startswith("Annex I ") and re.match(r"\d", clause.clause_id[8:]):
                references.append(f"§{clause.clause_id[8:]}")
            for reference in references:
                pattern = re.escape(reference).replace("§", r"§\s*")
                for match in re.finditer(rf"(?<![a-z0-9]){pattern}(?![a-z0-9]|\.\d)", query):
                    act = associated_act(query, *match.span(), act_mentions)
                    if act is None or act == clause.act_id:
                        hits[clause.key] = Hit(clause, "exact")
                        break

        bm25_query = re.sub(r"\be[ -]stop\b", "emergency stop", query)
        if "emergency stop" in bm25_query and re.search(r"\b(?:unlock|release|clear|reset)\w*\b", bm25_query):
            bm25_query += " disengaging restart"
        for node in self.bm25.retrieve(bm25_query):
            if node.score is not None and node.score > 0:
                clause = self.by_key[node.node.node_id]
                if not acts or clause.act_id in acts:
                    hits.setdefault(clause.key, Hit(clause, "bm25", float(node.score)))

        ranked = list(hits.values())
        # Keep explicit references and their linked context ahead of lower-ranked matches.
        expanded = []
        seen = set()
        for index, hit in enumerate(ranked):
            if hit.clause.key in seen:
                continue
            expanded.append(hit)
            seen.add(hit.clause.key)
            if index == 0 or hit.method == "exact" or (
                "2014/35/EU" in acts and hit.clause.act_id == "2014/35/EU"
            ):
                for key in RELATED_PROVISIONS.get(hit.clause.key, ()):
                    if key in self.by_key and key not in seen:
                        linked = hits.get(key)
                        if linked and linked.method == "exact":
                            expanded.append(linked)
                        else:
                            expanded.append(Hit(self.by_key[key], "related", linked.score if linked else None))
                        seen.add(key)
        retained = expanded[:self.top_k]
        included = {hit.clause.key for hit in retained}
        links = {}
        for hit in retained:
            for key in RELATED_PROVISIONS.get(hit.clause.key, ()):
                if key in self.by_key and key not in included:
                    links.setdefault(key, Hit(self.by_key[key], "related"))
        return [*retained, *links.values()]
