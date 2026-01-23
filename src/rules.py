import re

EMAIL_RE = re.compile(r"\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b")
CPF_RE = re.compile(r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b")
PHONE_RE = re.compile(r"\b(?:\+?55\s*)?(?:\(?\d{2}\)?\s*)?(?:9?\d{4})-?\d{4}\b")

def rule_hit(text: str) -> int:
    t = text or ""
    if EMAIL_RE.search(t):
        return 1
    if CPF_RE.search(t):
        return 1
    if PHONE_RE.search(t):
        return 1
    return 0
