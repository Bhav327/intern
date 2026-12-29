SUGGESTIONS = {
    "resume": "Use clear sections: Summary, Skills, Projects, Education, and Experience. Add measurable outcomes and tailor keywords to each internship.",
    "interview": "Use the STAR method: Situation, Task, Action, Result. Keep the context brief and explain your own contribution clearly.",
    "internship": "Complete your profile, list specific skills, and prioritize internships with overlapping required skills. Verify each employer and never pay a fee to secure a job.",
    "default": "I can help with internship search strategy, resume improvement, interview preparation, and skill-gap planning. Ask a specific question for more tailored guidance."
}

def answer_question(question: str) -> str:
    q = question.lower()
    for key in ("resume", "interview", "internship"):
        if key in q:
            return SUGGESTIONS[key]
    return SUGGESTIONS["default"]
