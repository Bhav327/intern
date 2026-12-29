from types import SimpleNamespace
from app.services.matching_service import score_internship

def test_matching_score_and_skills():
    item = SimpleNamespace(id=1, title="Python Intern", company="Example", required_skills="Python SQL", description="Build Python APIs", apply_url="", location="Remote")
    result = score_internship("Python SQL", "backend", item)
    assert result["match_score"] > 0
    assert "python" in result["matched_skills"]
