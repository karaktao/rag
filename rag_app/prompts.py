import json
import re

from .schemas import Evidence, Passage

PROMPT_VERSION = "2.2"
SYSTEM = """You rank legal source passages for the question shown after the sources.
Select one to five passage IDs whose text directly helps answer the question. Include conditions,
exceptions, and both sides of any comparison where the passages cover them. If none are relevant,
return an empty list. Return only the structured list of IDs, never legal conclusions or prose."""

LIST_ITEM = re.compile(r"^\s*(?:[—–•-]|\([a-z0-9]+\))\s", re.I)


def build_passages(evidence: list[Evidence]) -> list[Passage]:
    passages = []
    for item in evidence:
        groups = []
        for line in item.clause.text.splitlines():
            if not line.strip():
                continue
            if groups and LIST_ITEM.match(line) and (
                groups[-1][-1].rstrip().endswith(":") or LIST_ITEM.match(groups[-1][-1])
            ):
                groups[-1].append(line)
            else:
                groups.append([line])
        passages.extend(
            Passage(f"{item.id}P{index}", item, "\n".join(lines))
            for index, lines in enumerate(groups, 1)
        )
    return passages


def build_messages(question: str, passages: list[Passage]):
    items = [
        {"id": item.id, "act": item.evidence.clause.act_id,
         "clause": item.evidence.clause.clause_id, "text": item.text}
        for item in passages
    ]
    user = json.dumps({"passages": items, "question": question}, ensure_ascii=False)
    return [{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}]
