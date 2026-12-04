import re
from calendar import month_abbr, month_name
from datetime import date
from decimal import Decimal, InvalidOperation

from .references import explicit_references, normalize_reference, requested_acts
from .schemas import Claim, Draft, Evidence

MACHINERY = "2006/42/EC"
LVD = "2014/35/EU"
CHANGEOVER = date(2027, 1, 20)
TRANSITION_LINK = "https://eur-lex.europa.eu/eli/reg/2023/1230/2026-07-27/eng/pdf#page=50"
MONTHS = {label.lower(): number for labels in (month_name, month_abbr)
          for number, label in enumerate(labels) if number}
MONTH = "|".join(sorted(MONTHS, key=len, reverse=True))
DATES = re.compile(
    rf"\b(?:(?P<iso>20\d\d-\d\d?-\d\d?)"
    rf"|(?:(?P<day>\d{{1,2}})\s+)?(?P<month>{MONTH})\s+(?P<year>20\d\d)"
    rf"|(?P<us_month>{MONTH})\s+(?P<us_day>\d{{1,2}}),?\s+(?P<us_year>20\d\d))\b",
    re.I,
)
YEAR = re.compile(r"(?<![\d/.-])(20[2-9]\d)(?![\d/.-])")
PLACING = re.compile(
    r"\b(?:market|sold|sell|put into service|putting into service|appl(?:y|ies|icable|icability)|"
    r"governing|governs|rely|in force|conformity|compliant)\b|投放|上市|适用|合规",
    re.I,
)
MACHINERY_TOPIC = re.compile(r"\b(?:machinery|amr|agv|robot)\b|机械|机器人", re.I)
TODAY = re.compile(r"\b(?:today|currently|now|current|next month|next year)\b|今天|目前|现在", re.I)
NUMBER = r"(?:\d{1,3}(?:[ ,\u00a0]\d{3})+|\d+)(?:[.,]\d+)?"
VOLTAGE = re.compile(
    rf"(?<![\d.,])(?P<value>{NUMBER})\s*(?P<unit>k?v(?:olts?)?)\s*"
    rf"(?P<kind>ac|dc|alternating current|direct current)\b|"
    rf"\b(?P<prefix>ac|dc)\s+(?P<prefix_value>{NUMBER})\s*(?P<prefix_unit>k?v)\b",
    re.I,
)
VOLTAGE_RANGE = re.compile(rf"{NUMBER}\s*(?:to|[–—-])\s*{NUMBER}\s*k?v\b", re.I)
VOLTAGE_SCOPE = re.compile(r"\b(?:cover\w*|scope|appl(?:y|ies|icable))\b|范围|适用", re.I)
VOLTAGE_LIMITS = re.compile(
    r"between\s+(\d+)\s+and\s+(\d[\d\s]*)\s+V for alternating current\s+and\s+"
    r"between\s+(\d+)\s+and\s+(\d[\d\s]*)\s+V for direct current",
    re.I,
)
PRODUCT = re.compile(r"\b(?:charger|battery|adapter|power supply|this equipment|this device)\b|充电器|设备", re.I)
UNKNOWN = re.compile(r"\b(?:unknown|unspecified|not (?:yet )?(?:known|given|provided|specified|available))\b|未知|不明", re.I)


def gap(message: str, *, product: bool = False) -> Draft:
    return Draft(status="needs_product_info" if product else "insufficient_evidence",
                 claims=[], missing_information=[message])


def possible_dates(question: str) -> list[date]:
    dates = []
    positions = []
    for match in DATES.finditer(question):
        positions.append(match.span())
        try:
            if match["iso"]:
                dates.append(date(*(int(part) for part in match["iso"].split("-"))))
                continue
            month = MONTHS[(match["month"] or match["us_month"]).lower()]
            year = int(match["year"] or match["us_year"])
            day = match["day"] or match["us_day"]
            if day is None:
                # January 2027 without a day spans the changeover.
                dates.extend((date(year, month, 1), date(year, month, 28)))
            else:
                dates.append(date(year, month, int(day)))
        except ValueError:
            continue
    for match in YEAR.finditer(question):
        if not any(start <= match.start() < end for start, end in positions):
            year = int(match[1])
            dates.extend((date(year, 1, 1), date(year, 12, 31)))
    return dates


def temporal_gap(question: str, acts: set[str], today: date) -> Draft | None:
    if not PLACING.search(question) or (MACHINERY not in acts and not MACHINERY_TOPIC.search(question)):
        return None
    if acts and MACHINERY not in acts:
        return None
    dates = possible_dates(question)
    if TODAY.search(question):
        dates.append(today)
        if re.search(r"\bnext year\b", question, re.I):
            dates.append(date(today.year + 1, 12, 31))
        if re.search(r"\bnext month\b", question, re.I):
            dates.append(date(today.year + (today.month == 12), today.month % 12 + 1, 28))
    if not dates and today >= CHANGEOVER and re.search(
        r"\b(?:can|may|which law|which regulation|what law|what legislation)\b|是否适用", question, re.I
    ):
        dates.append(today)
    if dates and max(dates) >= CHANGEOVER:
        return gap(
            "The requested machinery applicability date reaches the 20 January 2027 changeover. "
            "The indexed Machinery Directive cannot establish the applicable regime for that scenario. "
            "Check the placement date and the transition conditions in "
            f"[Regulation (EU) 2023/1230, Articles 51–54]({TRANSITION_LINK})."
        )
    return None


def reference_gap(question: str, clauses, today: date, *, retrieved: bool = False) -> Draft | None:
    acts = requested_acts(question)
    known = {clause.act_id for clause in clauses}
    missing = acts - known
    if missing:
        if retrieved:
            return gap(f"No evidence for {', '.join(sorted(missing))} survived retrieval.")
        return gap(f"Requested legislation or standard outside the selected corpus: {', '.join(sorted(missing))}.")
    if date_gap := temporal_gap(question, acts, today):
        return date_gap
    for reference in explicit_references(normalize_reference(question)):
        prefix = reference.label.split("(")[0]
        paragraph = re.search(r"\((\d+)\)$", reference.label)
        matched = set()
        for clause in clauses:
            if reference.act and clause.act_id != reference.act:
                continue
            label = normalize_reference(clause.clause_id)
            direct = label == reference.label or label.startswith(reference.label + ",")
            family = label.startswith(reference.label + ".")
            contains_paragraph = paragraph and label == prefix and re.search(
                rf"(?m)^\s*{paragraph[1]}\.\s", clause.text
            )
            if direct or family or contains_paragraph:
                matched.add(clause.act_id)
        if not matched:
            where = f" in {reference.act}" if reference.act else ""
            if retrieved:
                return gap(f"The retrieved passages do not cover {reference.label}{where}.")
            return gap(f"No indexed provision matches {reference.label}{where}. Check the reference or corpus.")
        if len(matched) > 1:
            return gap(f"Specify the act for {reference.label}. It matches {', '.join(sorted(matched))}.")
    return None


def voltage_value(match: re.Match) -> tuple[Decimal, str]:
    raw = re.sub(r"\s", "", match["value"] or match["prefix_value"])
    if re.fullmatch(r"\d{1,3}(?:,\d{3})+(?:\.\d+)?", raw):
        raw = raw.replace(",", "")
    value = Decimal(raw.replace(",", "."))
    unit = match["unit"] or match["prefix_unit"]
    if unit.lower().startswith("k"):
        value *= 1000
    return value, (match["kind"] or match["prefix"]).lower()


def voltage_decision(question: str, evidence: list[Evidence]) -> Draft | None:
    if not VOLTAGE_SCOPE.search(question):
        return None
    scope = next((item for item in evidence if item.clause.act_id == LVD and item.clause.clause_id == "Article 1"), None)
    if scope is None:
        return None
    acts = requested_acts(question)
    if (acts and acts != {LVD}) or (not acts and not re.search(r"low[ -]voltage|低电压", question, re.I)):
        return None
    try:
        ratings = {voltage_value(match) for match in VOLTAGE.finditer(question)}
    except InvalidOperation:
        return gap("Clarify the rated voltage and its unit.", product=True)
    if not PRODUCT.search(question) and not ratings:
        return None
    if len(ratings) != 1 or UNKNOWN.search(question) or VOLTAGE_RANGE.search(question):
        return gap("Specify the relevant rated voltage and AC/DC type, and whether an Annex II exclusion applies.",
                   product=True)
    value, kind = next(iter(ratings))
    ac = kind in {"ac", "alternating current"}
    limits = VOLTAGE_LIMITS.search(scope.clause.text)
    if limits is None:
        return gap("The selected Article 1 text could not be verified for the voltage bounds.")
    ac_low, ac_high, dc_low, dc_high = (int(re.sub(r"\s", "", value)) for value in limits.groups())
    low, high = (ac_low, ac_high) if ac else (dc_low, dc_high)
    supplied = f"{value:f} V {'AC' if ac else 'DC'}"
    if not low <= value <= high:
        text = f"The stated {supplied} is outside the Article 1 voltage range of {low}–{high:,} V for that current type."
    else:
        text = f"The stated {supplied} is within the Article 1 voltage range of {low}–{high:,} V for that current type."
        if not re.search(r"\bvoltage (?:scope|range)\b", question, re.I):
            return Draft(
                status="needs_product_info",
                claims=[Claim(text=text, evidence_ids=[scope.id])],
                missing_information=["Check whether the equipment falls under an Annex II exclusion."],
            )
    return Draft(status="answered", claims=[Claim(text=text, evidence_ids=[scope.id])], missing_information=[])
