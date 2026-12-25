import re
from datetime import date
from ..core.config import SKILLS

MONTHS = "jan feb mar apr may jun jul aug sep oct nov dec".split()
DATE = r"(?:(\d{1,2})/|(%s)[a-z]*\.?\s+)((?:19|20)\d\d)" % "|".join(MONTHS)
RANGE = re.compile(DATE + r"\s*(?:-|–|—|to)\s*(?:" + DATE + r"|(present|current))", re.I)
DEGREE = re.compile(r"\b(bachelor|master|ph\.?d|diploma|b\.?tech|m\.?tech|b\.e\.|b\.?sc|m\.?sc|mba)", re.I)
TITLE = re.compile(r"\b(engineer|developer|scientist|analyst|manager|consultant|architect|intern)\b", re.I)

def skills(text):
    low = text.lower()
    return {s for s, alts in SKILLS.items()
            if any(re.search(rf"(?<![\w+#.]){re.escape(a)}(?![\w+#]|\.\w)", low) for a in [s, *alts])}

def _month(num, name, year):
    return int(year) * 12 + (int(num) if num else MONTHS.index(name[:3].lower()) + 1) - 1

def years(text):
    spans = []
    for m in RANGE.finditer(text):
        context = text[max(0, m.start() - 120):m.start()]
        if DEGREE.search(context):
            continue  # study dates are not work experience
        today = date.today()
        end = today.year * 12 + today.month - 1 if m[7] else _month(*m.group(4, 5, 6))
        spans.append((_month(*m.group(1, 2, 3)), end + 1))
    total, last = 0, 0
    for start, end in sorted(spans):  # merge overlapping jobs
        total += max(0, end - max(start, last))
        last = max(last, end)
    stated = [float(x) for x in re.findall(r"(\d+(?:\.\d+)?)\+?\s*years?", text, re.I) if float(x) < 45]
    return max([round(total / 12, 1), *stated])

def profile(text):
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    pick = lambda rx: [l for l in lines if rx.search(l) and len(l) < 100][:3]
    return {"skills": skills(text), "years": years(text), "education": pick(DEGREE), "titles": pick(TITLE)}
