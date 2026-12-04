from dataclasses import dataclass
from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, HttpUrl, field_validator


class Clause(BaseModel):
    celex: str
    clause_id: str
    act_id: str
    scope_tag: str
    title: str
    context: list[str]
    text: str
    language: Literal["en"]
    version_date: date
    source_url: HttpUrl
    source_snapshot: str

    @field_validator("celex", "clause_id", "title", "text", "act_id", "scope_tag")
    @classmethod
    def nonempty(cls, value):
        if not value.strip():
            raise ValueError("Expected non-empty clause field.")
        return value

    @property
    def key(self):
        return f"{self.celex}|{self.clause_id}"


@dataclass(frozen=True)
class Hit:
    clause: Clause
    method: Literal["exact", "bm25", "related"]
    score: float | None = None


@dataclass(frozen=True)
class Evidence:
    id: str
    hit: Hit

    @property
    def clause(self):
        return self.hit.clause


class Claim(BaseModel):
    model_config = ConfigDict(extra="forbid")
    text: str
    evidence_ids: list[str] = Field(min_length=1)


class Draft(BaseModel):
    model_config = ConfigDict(extra="forbid")
    status: Literal["answered", "needs_product_info", "insufficient_evidence", "guidance"]
    claims: list[Claim]
    missing_information: list[str]
    message: str | None = None


class PassageSelection(BaseModel):
    model_config = ConfigDict(extra="forbid")
    passage_ids: list[str] = Field(max_length=5)


@dataclass(frozen=True)
class Passage:
    id: str
    evidence: Evidence
    text: str


@dataclass(frozen=True)
class Answer:
    draft: Draft
    candidates: list[Hit]
    evidence: list[Evidence]


class GenerationError(RuntimeError):
    """The model did not return a usable response."""
