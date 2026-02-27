import gradio as gr
import tempfile
from skill_matcher import analyze_all
from visualizer import create_dashboard
from utils import extract_text_from_pdf
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

# -----------------------------
# Generate PDF report
# -----------------------------
def generate_pdf_report(result):
    tmp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
    c = canvas.Canvas(tmp_file.name, pagesize=A4)
    width, height = A4
    y = height - 50

    # Title
    c.setFont("Helvetica-Bold", 18)
    c.drawString(50, y, "📄 AI-Based Skill Gap Analysis Report")
    y -= 40

    # Match Summary
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "📊 Match Summary")
    y -= 20
    c.setFont("Helvetica", 12)
    c.drawString(60, y, f"Job Match: {result['match_score']}%")
    y -= 18
    c.drawString(60, y, f"Market Readiness: {result['market_score']}%")
    y -= 18
    c.drawString(60, y, f"Hiring Success: {result['hiring_success']}%")
    y -= 30

    # Skill Analysis
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "🧠 Skill Analysis")
    y -= 20
    c.setFont("Helvetica", 12)
    c.drawString(60, y, "Matching Skills: " + (", ".join(result['common']) if result['common'] else "None"))
    y -= 18
    c.drawString(60, y, "Skill Gaps: " + (", ".join(result['gaps']) if result['gaps'] else "None"))
    y -= 18
    c.drawString(60, y, "High Demand Missing: " + (", ".join(result['high_demand_missing']) if result['high_demand_missing'] else "None"))
    y -= 30

    # Career Recommendations
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "🎯 Career Recommendations")
    y -= 20
    c.setFont("Helvetica", 12)
    c.drawString(60, y, ", ".join(result['roles']) if result['roles'] else "None")
    y -= 30

    # Roadmap
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "📚 Personalized Roadmap")
    y -= 20
    c.setFont("Helvetica", 12)
    for step in result['roadmap']:
        if y < 50:
            c.showPage()
            y = height - 50
            c.setFont("Helvetica", 12)
        c.drawString(60, y, f"• {step}")
        y -= 16

    # Feedback
    y -= 10
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "📝 Resume Feedback")
    y -= 20
    c.setFont("Helvetica", 12)
    for fb in result['feedback']:
        if y < 50:
            c.showPage()
            y = height - 50
            c.setFont("Helvetica", 12)
        c.drawString(60, y, f"• {fb}")
        y -= 16

    c.save()
    return tmp_file.name

# -----------------------------
# Main Analysis Function
# -----------------------------
def run_analysis(resume_file, job_desc):
    if resume_file is None or job_desc.strip() == "":
        return gr.update(visible=False), "", "", "", "", "", "", "", "", None, None

    # Extract resume text
    resume_text = extract_text_from_pdf(resume_file.name)

    # Run analysis
    result = analyze_all(resume_text, job_desc)

    # Create dashboard chart
    chart = create_dashboard(
        result.get("common", []),
        result.get("gaps", []),
        result.get("high_demand_missing", []),
        len(result.get("common", [])),
        len(result.get("gaps", []))
    )

    # Generate PDF report
    pdf_file_path = generate_pdf_report(result)

    # Return all outputs
    return (
        gr.update(visible=True),
        f"{result['match_score']}%",
        f"{result['market_score']}%",
        f"{result['hiring_success']}%",
        "\n".join(result['common']) if result['common'] else "No matching skills",
        "\n".join(result['gaps']) if result['gaps'] else "No skill gaps",
        "\n".join(result['high_demand_missing']) if result['high_demand_missing'] else "Strong market coverage",
        "\n".join(result['roles']) if result['roles'] else "No strong role match",
        "\n".join(result['roadmap']) if result['roadmap'] else "No roadmap required",
        "\n".join(result['feedback']),
        chart,
        pdf_file_path
    )

# -----------------------------
# UI DESIGN
# -----------------------------
with gr.Blocks(title="AI-Based Skill Gap Identification System") as demo:

    gr.Markdown("# 🤖 AI-Based Skill Gap Identification System")
    gr.Markdown("### Identify Skill Gaps • Compare Market Requirements • Improve Hiring Success")

    # Input Section
    with gr.Row():
        resume_input = gr.File(label="📄 Upload Resume (PDF)")
        job_input = gr.Textbox(label="📝 Paste Job Description", lines=8)

    analyze_btn = gr.Button("🔍 Analyze Resume")

    # Output Section (Hidden Initially)
    output_section = gr.Column(visible=False)
    with output_section:
        # Match Summary
        gr.Markdown("## 📊 MATCH SUMMARY")
        with gr.Row():
            match_output = gr.Textbox(label="🎯 Job Match %")
            readiness_output = gr.Textbox(label="📈 Market Readiness %")
            hiring_output = gr.Textbox(label="💼 Hiring Success Indicator")

        # Visual Dashboard
        gr.Markdown("## 📈 VISUAL DASHBOARD")
        chart_output = gr.Plot()

        # Skill Analysis
        gr.Markdown("## 🧠 SKILL ANALYSIS")
        matched_skills = gr.Textbox(label="✅ Matching Skills", lines=6)
        missing_skills = gr.Textbox(label="❌ Skill Gaps", lines=6)
        high_demand = gr.Textbox(label="🔥 High Demand Missing Skills", lines=6)

        # Career Recommendation
        gr.Markdown("## 🎯 CAREER RECOMMENDATION")
        role_output = gr.Textbox(label="Recommended Roles")

        # Roadmap
        gr.Markdown("## 📚 PERSONALIZED ROADMAP")
        roadmap_output = gr.Textbox(label="Weekly Learning Plan", lines=6)

        # Resume Feedback
        gr.Markdown("## 📝 RESUME IMPROVEMENT FEEDBACK")
        feedback_output = gr.Textbox(label="Actionable Suggestions", lines=6)

        # Download PDF Report
        gr.Markdown("## 📄 DOWNLOAD REPORT")
        report_download = gr.File(label="Download Skill Gap Report")

    # Button click event
    analyze_btn.click(
        run_analysis,
        inputs=[resume_input, job_input],
        outputs=[
            output_section,
            match_output,
            readiness_output,
            hiring_output,
            matched_skills,
            missing_skills,
            high_demand,
            role_output,
            roadmap_output,
            feedback_output,
            chart_output,
            report_download
        ]
    )

demo.launch()