import re

# --- Skill & keyword reference lists ---
COMMON_SKILLS = [
    "python", "java", "c++", "html", "css", "javascript", "react", "node.js",
    "sql", "machine learning", "data analysis", "communication", "leadership",
    "git", "teamwork", "problem solving", "critical thinking"
]

FORMAT_HINTS = ["font", "bold", "italic", "margin", "heading", "section"]

def clean_text(text):
    """Remove special characters and make lowercase"""
    return re.sub(r'[^a-zA-Z0-9\s]', '', text).lower()

def keyword_match(resume_text, jd_text):
    """Calculate keyword match score"""
    resume_words = set(clean_text(resume_text).split())
    jd_words = set(clean_text(jd_text).split())
    common = resume_words.intersection(jd_words)
    score = round(len(common) / len(jd_words) * 100, 2) if jd_words else 0
    return score, list(jd_words - resume_words)

def skill_match(resume_text):
    """Match resume with common technical/non-technical skills"""
    resume_text = clean_text(resume_text)
    matched = [skill for skill in COMMON_SKILLS if skill in resume_text]
    score = round(len(matched) / len(COMMON_SKILLS) * 100, 2)
    return score, list(set(COMMON_SKILLS) - set(matched))

def formatting_score(resume_text):
    """Basic formatting estimation"""
    sections = ["education", "experience", "skills", "projects", "summary"]
    count = sum(1 for s in sections if s in resume_text.lower())
    return round(count / len(sections) * 100, 2)

def readability_score(resume_text):
    """Estimate readability based on average sentence length"""
    sentences = re.split(r'[.!?]', resume_text)
    words = resume_text.split()
    avg_len = len(words) / max(len(sentences), 1)
    score = max(0, min(100, 100 - abs(avg_len - 15) * 5))  # Ideal ~15 words per sentence
    return round(score, 2)

def match_resume_with_jd(resume_text, jd_text):
    """Main function to analyze resume against job description"""
    kw_score, missing_kw = keyword_match(resume_text, jd_text)
    skill_score, missing_skills = skill_match(resume_text)
    format_score = formatting_score(resume_text)
    read_score = readability_score(resume_text)

    overall = round((kw_score + skill_score + format_score + read_score) / 4, 2)

    suggestions = []
    if kw_score < 60:
        suggestions.append("Add more job-specific keywords to your resume.")
    if skill_score < 60:
        suggestions.append("Include relevant technical and soft skills.")
    if format_score < 60:
        suggestions.append("Consider organizing your resume into standard sections (Education, Skills, Projects, etc).")
    if read_score < 60:
        suggestions.append("Simplify long sentences to improve readability.")

    return {
        "overall_score": overall,
        "keyword_match": kw_score,
        "skill_match": skill_score,
        "formatting": format_score,
        "readability": read_score,
        "missing_keywords": missing_kw + missing_skills,
        "suggestions": suggestions
    }