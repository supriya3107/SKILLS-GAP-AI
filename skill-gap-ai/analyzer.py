from skills_db import SKILLS_DB
from training_db import TRAINING_DB
from market_data import HIGH_DEMAND_SKILLS
from career_roles import ROLE_MAPPING

def extract_skills(text):
    return [skill for skill in SKILLS_DB if skill in text.lower()]

def analyze_all(resume_text, job_text):

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_text)

    common = list(set(resume_skills) & set(job_skills))
    gaps = list(set(job_skills) - set(resume_skills))

    match_score = int((len(common)/len(job_skills))*100) if job_skills else 0

    # Market readiness
    high_demand_missing = list(set(HIGH_DEMAND_SKILLS) - set(resume_skills))
    market_score = int((len(resume_skills)/len(HIGH_DEMAND_SKILLS))*100)

    # Career recommendation
    role_scores = {}
    for role, skills in ROLE_MAPPING.items():
        score = len(set(skills) & set(resume_skills))
        role_scores[role] = score
    recommended_roles = sorted(role_scores, key=role_scores.get, reverse=True)[:2]

    # Resume feedback
    feedback = []
    if match_score < 60:
        feedback.append("Add more job-relevant keywords.")
    if high_demand_missing:
        feedback.append("Consider learning high demand skills.")
    feedback.append("Add measurable achievements in projects.")

    # Roadmap
    roadmap = []
    for skill in gaps[:3]:
        course = TRAINING_DB.get(skill,"Online Certification Recommended")
        roadmap.append(f"Learn {skill.title()} → {course}")

    return {
        "match_score": match_score,
        "common": common,
        "gaps": gaps,
        "market_score": market_score,
        "high_demand_missing": high_demand_missing,
        "recommended_roles": recommended_roles,
        "feedback": feedback,
        "roadmap": roadmap
    }