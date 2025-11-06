import re
from rapidfuzz import fuzz

def clean_text(text: str) -> str:
    """
    Cleans and normalizes text by:
      - Lowercasing
      - Removing punctuation and extra spaces
      - Stripping non-alphanumeric characters
    """
    if not text:
        return ""
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def highlight_keywords(text: str, keywords: list) -> str:
    """
    Highlights keywords in the text (useful for frontend display).
    Returns HTML with <mark> tags for each found keyword.
    """
    highlighted = text
    for kw in sorted(keywords, key=len, reverse=True):  # longest words first
        pattern = re.compile(r'\b' + re.escape(kw.lower()) + r'\b', re.IGNORECASE)
        highlighted = pattern.sub(f"<mark>{kw}</mark>", highlighted)
    return highlighted


def fuzzy_match_score(text1: str, text2: str) -> float:
    """
    Returns a fuzzy match ratio between two strings (0–100).
    Useful for partial keyword matching or sentence similarity.
    """
    if not text1 or not text2:
        return 0.0
    return round(fuzz.token_sort_ratio(text1, text2), 2)


def extract_skills_from_text(text: str, skill_list: li