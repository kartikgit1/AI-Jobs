from pathlib import Path
import json
import pandas as pd
import plotly.express as px
import streamlit as st
from src.core import extract_text, match_job, extract_skills, audit_achievements, draft_bullet, star_outline

st.set_page_config(page_title="CareerLens AI", page_icon="🎯", layout="wide")
st.title("🎯 CareerLens AI")
st.caption("Explainable resume intelligence · Job matching · Evidence audit · Interview preparation")
st.info("Privacy-first demo: documents are processed in this app session. No resume is uploaded to an external API.")

with st.sidebar:
    st.header("How it works")
    st.markdown("1. Upload a resume\n2. Paste a target job description\n3. Review match and skill gaps\n4. Audit achievements\n5. Export a preparation report")
    st.caption("Matching is a heuristic aid, not a hiring decision or a prediction of interview selection.")

resume_file = st.file_uploader("Upload resume", type=["pdf", "docx", "txt", "md"])
jd = st.text_area("Paste target Job Description", height=220, placeholder="Paste the complete job description here...")
if resume_file:
    try:
        resume = extract_text(resume_file.name, resume_file.getvalue())
        if not resume:
            st.error("No extractable text found. If this is a scanned PDF, run OCR first and upload a text-based PDF.")
        else:
            with st.expander("Extracted resume text", expanded=False):
                st.write(resume)
            skills = extract_skills(resume)
            st.subheader("Resume skill inventory")
            if skills:
                cols = st.columns(min(3, len(skills)))
                for i, (category, values) in enumerate(skills.items()):
                    cols[i % len(cols)].markdown(f"**{category}**\n\n" + ", ".join(values))
            else:
                st.warning("No skills from the built-in taxonomy were detected. You can extend the taxonomy in src/core.py.")
            report = {"file": resume_file.name, "skills": skills}
            if jd.strip():
                result = match_job(resume, jd)
                st.subheader("Job-description match")
                c1, c2, c3 = st.columns(3)
                c1.metric("Indicative match score", f"{result['score']}/100")
                c2.metric("Text similarity", f"{result['similarity']}%")
                c3.metric("JD skill coverage", f"{result['skill_coverage']}%")
                st.caption("Weighted heuristic: 65% TF-IDF cosine similarity + 35% explicit skill coverage. This is not a validated hiring score.")
                left, right = st.columns(2)
                left.markdown("**Matched skills**")
                left.write(result["matched_skills"] or "No explicit matches detected")
                right.markdown("**Potential skill gaps**")
                right.write(result["missing_skills"] or "No gaps detected in the current taxonomy")
                if result["jd_skills"]:
                    df = pd.DataFrame({"Skill": result["jd_skills"], "Status": ["Matched" if s in result["matched_skills"] else "Gap" for s in result["jd_skills"]]})
                    st.plotly_chart(px.bar(df, x="Skill", color="Status", title="Target JD skill coverage"), use_container_width=True)
                report["job_match"] = result
            st.subheader("Achievement evidence audit")
            audit = audit_achievements(resume)
            if audit:
                st.dataframe(pd.DataFrame(audit), use_container_width=True, hide_index=True)
            else:
                st.write("No achievement-style sentences detected. Check that your resume contains selectable text.")
            report["achievement_audit"] = audit
            st.subheader("Interview preparation")
            if audit:
                selected = st.selectbox("Choose an achievement", options=range(len(audit)), format_func=lambda i: audit[i]["achievement"][:100])
                st.markdown("**Conservative resume wording**")
                st.write(draft_bullet(audit[selected]["achievement"]))
                st.markdown("**STAR interview outline**")
                for k, v in star_outline(audit[selected]["achievement"]).items():
                    st.markdown(f"**{k}:** {v}")
            report_json = json.dumps(report, indent=2, ensure_ascii=False)
            st.download_button("Download analysis report (JSON)", report_json, file_name="careerlens_report.json", mime="application/json")
            md = ["# CareerLens AI — Resume Analysis", f"**Resume:** {resume_file.name}", "", "## Skill inventory"]
            for category, values in skills.items(): md.append(f"- **{category}:** {', '.join(values)}")
            if "job_match" in report:
                r = report["job_match"]
                md += ["", "## Job match", f"- Indicative score: {r['score']}/100", f"- Text similarity: {r['similarity']}%", f"- JD skill coverage: {r['skill_coverage']}%", f"- Matched: {', '.join(r['matched_skills'])}", f"- Gaps: {', '.join(r['missing_skills'])}"]
            md += ["", "## Achievement audit"]
            for a in audit: md += [f"### {a['status']}", a['achievement'], f"_Suggestion: {a['suggestion']}_", ""]
            st.download_button("Download readable report (Markdown)", "\n".join(md), file_name="careerlens_report.md", mime="text/markdown")
    except Exception as exc:
        st.error(f"Could not process this file: {exc}")
else:
    st.markdown("### Try the demo")
    st.write("Upload a text-based resume and paste a job description to generate a transparent analysis.")
