import re

def normalize_phone(raw: str) -> str | None:
    if not raw:
        return None

    s = raw.strip()

    
    s = re.sub(r"[ \-\(\)]", "", s)

    
    if s.count("+") > 1:
        return None
    if "+" in s and not s.startswith("+"):
        return None

    digits = s[1:] if s.startswith("+") else s

    
    if not digits.isdigit():
        return None

    
    if not (10 <= len(digits) <= 15):
        return None

    return s

    
    