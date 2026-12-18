import re
import pdfplumber

KEYWORDS = {
    "Bond": r"\bbond\b|service agreement|minimum (service )?period",
    "Notice period": r"notice period|\bnotice of\b|days?(?:['’]s?)? notice|months?(?:['’]s?)? notice",
    "Clawback": r"claw ?back|recover|refund|repay",
    "Probation": r"probation",
    "Restriction": r"non[- ]?compete|non[- ]?solicit|competitor",
    "Salary": r"\bctc\b|salary|variable pay|bonus",
}


def read_pdf(file):
    with pdfplumber.open(file) as pdf:
        return "\n".join(page.extract_text() or "" for page in pdf.pages)


def mask_personal(text):
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.-]+", "[EMAIL]", text)
    text = re.sub(r"(?<!\d)(\+91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}(?!\d)", "[PHONE]", text)
    text = re.sub(r"\b[A-Z]{5}\d{4}[A-Z]\b", "[PAN]", text)
    text = re.sub(r"(?<!\d)\d{4}\s?\d{4}\s?\d{4}(?!\d)", "[AADHAAR]", text)
    return text


def find_clauses(text):
    flat = re.sub(r"\s+", " ", text)
    sentences = re.split(r"(?<=[.!?;])\s+(?=[A-Z0-9(])", flat)
    found = {}
    for label, pattern in KEYWORDS.items():
        hits = [s for s in sentences if re.search(pattern, s, re.IGNORECASE)]
        if hits:
            found[label] = hits
    return found


def find_amounts(text):
    flat = re.sub(r"\s+", " ", text)

    def grab(pattern):
        m = re.search(pattern, flat, re.IGNORECASE)
        return int(m.group(1).replace(",", "")) if m else 0

    def lakhs(pattern):
        m = re.search(pattern, flat, re.IGNORECASE)
        return round(float(m.group(1)) * 100000) if m else 0

    ctc = grab(r"\bctc\b[^0-9]{0,40}(\d[\d,]{4,})") or lakhs(
        r"\bctc\b[^0-9]{0,40}(\d+(?:\.\d+)?)\s*(?:lpa|lakhs?)")
    variable = grab(r"variable pay[^0-9]{0,40}(\d[\d,]{3,})") or lakhs(
        r"variable pay[^0-9]{0,40}(\d+(?:\.\d+)?)\s*(?:lpa|lakhs?)")
    return ctc, variable