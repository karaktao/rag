import json

from .config import ROOT, Profile
from .schemas import Clause

CORPUS = ROOT / "corpus"
FILES = {
    "machinery": ("machinery-directive.jsonl",),
    "extended": ("machinery-directive.jsonl", "electrical-emc.jsonl"),
}


def load_corpus(profile: Profile) -> list[Clause]:
    records = {}
    for filename in FILES[profile]:
        path = CORPUS / filename
        with path.open(encoding="utf-8") as source:
            for number, line in enumerate(source, 1):
                if not line.strip():
                    continue
                try:
                    row = json.loads(line)
                    if filename == "machinery-directive.jsonl":
                        row.setdefault("act_id", "2006/42/EC")
                        row.setdefault("scope_tag", "machinery")
                    clause = Clause.model_validate(row)
                    snapshot = (CORPUS / clause.source_snapshot).resolve()
                    if not snapshot.is_relative_to(CORPUS) or not snapshot.is_file():
                        raise ValueError("Local source snapshot is missing or outside corpus/.")
                    if clause.key in records:
                        raise ValueError(f"Duplicate clause {clause.key}")
                except (ValueError, AttributeError) as error:
                    raise ValueError(f"{path}:{number}: {error}") from error
                records[clause.key] = clause
    return list(records.values())
