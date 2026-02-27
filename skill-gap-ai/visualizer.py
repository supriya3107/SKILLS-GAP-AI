import plotly.graph_objects as go

# -----------------------------
# RADAR CHART FOR SKILL COMPARISON
# -----------------------------
def create_dashboard(candidate_skills, job_skills, market_skills, matched_count, missing_count):
    """
    Generates a radar chart comparing candidate skills, job description skills,
    and market demand skills, along with a skill summary.
    """

    # 1️⃣ Combine all skills to form axes
    all_skills = list(set(candidate_skills + job_skills + market_skills))
    all_skills.sort()  # optional: keep skills in alphabetical order for clarity

    # 2️⃣ Create score arrays (1 = skill present, 0 = missing)
    candidate_scores = [1 if skill in candidate_skills else 0 for skill in all_skills]
    job_scores = [1 if skill in job_skills else 0 for skill in all_skills]
    market_scores = [1 if skill in market_skills else 0 for skill in all_skills]

    # 3️⃣ Create Plotly Figure
    fig = go.Figure()

    fig.add_trace(go.Scatterpolar(
        r=candidate_scores,
        theta=all_skills,
        fill='toself',
        name='Candidate',
        line_color='blue',
        opacity=0.5
    ))

    fig.add_trace(go.Scatterpolar(
        r=job_scores,
        theta=all_skills,
        fill='toself',
        name='Job Description',
        line_color='green',
        opacity=0.5
    ))

    fig.add_trace(go.Scatterpolar(
        r=market_scores,
        theta=all_skills,
        fill='toself',
        name='Market Demand',
        line_color='red',
        opacity=0.5
    ))

    # 4️⃣ Update Layout
    fig.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, 1])
        ),
        title="📊 Skill Gap Radar Chart",
        showlegend=True,
        legend=dict(x=0.85, y=1.1)
    )

    return fig