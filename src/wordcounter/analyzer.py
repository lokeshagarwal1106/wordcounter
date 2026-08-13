import re
from collections import Counter

WORDS = re.compile(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*")
SENTENCES = re.compile(r"[^.!?]+[.!?]*")


def syllables(word: str) -> int:
    groups = re.findall(r"[aeiouy]+", word.lower())
    count = len(groups)
    if word.lower().endswith("e") and count > 1:
        count -= 1
    return max(1, count)


def analyze(text: str) -> dict:
    words = WORDS.findall(text)
    sentences = [s for s in SENTENCES.findall(text) if WORDS.search(s)]
    paragraphs = [p for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]
    normalized = [w.lower() for w in words]
    total = len(words)
    sentence_count = len(sentences)
    reading = total / 200 if total else 0
    grade = 0.0
    if total and sentence_count:
        grade = 0.39 * (total / sentence_count) + 11.8 * (sum(syllables(w) for w in words) / total) - 15.59
    return {
        "words": total,
        "unique_words": len(set(normalized)),
        "characters": len(text),
        "characters_no_spaces": len(re.sub(r"\s", "", text)),
        "sentences": sentence_count,
        "paragraphs": len(paragraphs),
        "reading_minutes": round(reading, 2),
        "speaking_minutes": round(total / 130, 2) if total else 0,
        "lexical_diversity": round(len(set(normalized)) / total, 3) if total else 0,
        "flesch_kincaid_grade": round(max(0, grade), 1),
        "top_words": Counter(normalized).most_common(10),
    }
