import re
from collections import Counter

def tokens(text: str) -> set[str]:
    return {x.lower() for x in re.findall(r"[a-zA-Z][a-zA-Z+#.]{1,}", text or "")}

def score_internship(student_skills: str, interests: str, internship) -> dict:
    student = tokens(student_skills) | tokens(interests)
    required = tokens(internship.required_skills)
    description = tokens(internship.title + " " + internship.description)
    overlap = student & required
    denominator = len(required) or 1
    skill_score = len(overlap) / denominator
    context_score = len(student & description) / max(len(student), 1)
    score = round(min(100, (0.8 * skill_score + 0.2 * context_score) * 100), 1)
    return {"internship_id": internship.id, "title": internship.title, "company": internship.company,
            "match_score": score, "matched_skills": sorted(overlap), "missing_skills": sorted(required - student),
            "apply_url": internship.apply_url, "location": internship.location}
