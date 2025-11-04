import re


URGENCY_PATTERNS = [
r"\b(asap|urgent|immediately|important)\b",
r"\b(deadline|due date|due by|due:)\b",
r"\b(today|tomorrow|by tomorrow|EOD|end of day)\b",
]


BASE_WEIGHTS = {
'urgent': 1.2,
'work_priority': 1.0,
'medium_priority': 0.6,
'low_priority': 0.3,
'promotion': 0.05,
'spam': 0.01
}




def detect_urgency(text: str) -> bool:
    t = (text or '').lower()
    for p in URGENCY_PATTERNS:
        if re.search(p, t, flags=re.IGNORECASE):
            return True
    if re.search(r"\b\d{1,2}[:.]\d{2}\b", t):
        return True
    return False

def compute_score(classification_result, meta):
    labels = classification_result['labels']
    scores = classification_result['scores']
    top_label = labels[0]
    top_score = scores[0]
    weight = BASE_WEIGHTS.get(top_label, 0.2)
    score = weight * top_score * 100

    if meta.get('has_attachment'):
        score += 8
    if detect_urgency(meta.get('body', '')):
        score += 25
    if meta.get('freq_from', 0) >= 3:
        score += 10
    if len(meta.get('body', '')) > 1000:
        score += 5
    if re.search(r"\b(invoice|payment|due amount)\b", meta.get('body', ''), flags=re.IGNORECASE):
        score += 6

    return max(score, 0), top_label