import re

# -----------------------------
# MARKET SKILLS & ROLE MAPPING
# -----------------------------
MARKET_SKILLS = [
    "python", "sql", "machine learning", "data analysis",
    "communication", "aws", "excel", "power bi",
    "deep learning", "tableau", "statistics"
]

ROLE_MAPPING = {
    "Data Analyst": ["sql", "excel", "power bi", "tableau", "data analysis"],
    "Data Scientist": ["python", "machine learning", "statistics", "deep learning"],
    "Cloud Engineer": ["aws", "python"],
    "Business Analyst": ["excel", "communication", "sql"]
}

TRAINING_DB = {
    "python": "Python Bootcamp – Udemy",
    "sql": "SQL Certification – Coursera",
    "machine learning": "ML Specialization – Coursera",
    "data analysis": "Data Analysis Course – Coursera",
    "aws": "AWS Cloud Practitioner",
    "react": "React Developer Course",
    "communication": "Business Communication Program",
    "excel": "Excel Mastery – Udemy",
    "power bi": "Power BI Dashboard Course"
}

# -----------------------------
# SKILL EXTRACTION
# -----------------------------
def extract_skills(text):
    text = text.lower()
    found = [skill for skill in MARKET_SKILLS if re.search(r"\b" + re.escape(skill) + r"\b", text)]
    return list(set(found))

# -----------------------------
# ROLE RECOMMENDATION
# -----------------------------
def recommend_roles(resume_skills):
    recommendations = []
    for role, skills in ROLE_MAPPING.items():
        score = len(set(resume_skills).intersection(skills))
        if score >= 2:
            recommendations.append(role)
    return recommendations[:3]

# -----------------------------
# ENHANCED RESUME FEEDBACK
# -----------------------------
def resume_feedback(resume_text, missing_skills):
    feedback = []

    if missing_skills:
        feedback.append("Add projects demonstrating: " + ", ".join(missing_skills))
    
    if "achieved" not in resume_text.lower() and "improved" not in resume_text.lower():
        feedback.append("Include measurable results (e.g., improved X by Y%).")
    
    feedback.append("Use strong action verbs (Developed, Implemented, Managed).")
    feedback.append("Keep formatting clean and ATS-friendly.")

    return feedback

# -----------------------------
# ROADMAP GENERATION
# -----------------------------
def generate_roadmap(missing_skills):
    roadmap = []
    week = 1
    skill_plans = {
        "python": ["Learn basics", "Practice small projects", "Build portfolio project"],
        "sql": ["SELECT, WHERE, JOINS", "Practice queries", "Mini database project"],
        "machine learning": ["Regression & Classification", "Use scikit-learn", "Deploy ML project"],
        "data analysis": ["Pandas & NumPy", "Perform EDA", "Insights report"],
        "aws": ["EC2 & S3 basics", "Deploy sample project", "Learn cloud fundamentals"],
        "excel": ["Formulas & pivot tables", "Data cleaning", "Build dashboard"],
        "power bi": ["Connect datasets", "Build dashboards", "Create interactive report"]
    }

    for skill in missing_skills:
        roadmap.append(f"\n📅 Weeks {week}-{week+1}: {skill.upper()}")
        if skill in skill_plans:
            for step in skill_plans[skill]:
                roadmap.append(f"  • {step}")
        else:
            roadmap.append(f"  • Learn fundamentals of {skill}")
            roadmap.append(f"  • Build a mini project for practice")
        roadmap.append("  🎯 Outcome: Add this project to your resume")
        week += 2

    if not roadmap:
        roadmap.append("🎉 No major skill gaps found. Focus on advanced projects & interview prep.")
    
    return roadmap

# -----------------------------
# MAIN ANALYSIS ENGINE
# -----------------------------
def analyze_all(resume_text, job_desc):
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_desc)

    resume_set = set(resume_skills)
    job_set = set(job_skills)
    market_set = set(MARKET_SKILLS)

    common = list(resume_set & job_set)
    gaps = list(job_set - resume_set)
    high_demand_missing = list(market_set - resume_set)

    match_score = round((len(common)/len(job_set))*100, 2) if job_set else 0
    market_score = round((len(resume_set & market_set)/len(market_set))*100, 2)
    hiring_success = round(match_score*0.6 + market_score*0.4, 2)

    return {
        "match_score": match_score,
        "market_score": market_score,
        "hiring_success": hiring_success,
        "common": common,
        "gaps": gaps,
        "high_demand_missing": high_demand_missing,
        "roles": recommend_roles(resume_skills),
        "roadmap": generate_roadmap(gaps),
        "feedback": resume_feedback(resume_text, gaps),
        "candidate_skills": resume_skills,
        "job_skills": job_skills,
        "market_skills": list(market_set)
    }