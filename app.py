from __future__ import annotations
import json
from pathlib import Path
import tempfile
import streamlit as st
from medalmind.pipeline import run_pipeline
from medalmind.tools.repo_writer import write_repo_scaffold, zip_directory

st.set_page_config(page_title="MedalMind", page_icon="🏅", layout="wide")
st.title("🏅 MedalMind")
st.subheader("Paste a Kaggle competition. Get an iteration-ready repo.")

sample = Path("examples/capstone_brief.md").read_text(encoding="utf-8")
with st.sidebar:
    st.header("Input")
    use_sample = st.checkbox("Use bundled capstone example", value=True)
    project_slug = st.text_input("Generated repo name", value="kaggle-capstone-agent")
    st.caption("Local-first demo. No external calls are required.")

brief = st.text_area("Competition context, rules, discussions, notebook notes, or code snippets", value=sample if use_sample else "", height=360)
run = st.button("Build competition repo plan", type="primary")

if run and brief.strip():
    result = run_pipeline(brief)
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(["Brief", "Compliance", "Repo Plan", "Roadmap", "Generated Files", "Agent Trace"])
    with tab1:
        st.header("Competition Brief")
        c1, c2, c3 = st.columns(3)
        c1.metric("Detected deliverables", len(result.brief.deliverables))
        c2.metric("Submission risks", len(result.risk_report.high) + len(result.risk_report.medium))
        c3.metric("Roadmap steps", len(result.roadmap))
        st.markdown(f"**Objective:** {result.brief.objective}")
        st.markdown(f"**Recommended track:** {result.brief.recommended_track}")
        st.markdown(f"**Deadline:** {result.brief.deadline}")
        st.markdown("**Deliverables**")
        st.write(result.brief.deliverables)
        st.markdown("**Judging signals**")
        st.write(result.brief.judging_signals)
    with tab2:
        st.header("Rules & Compliance Risk Scanner")
        if result.risk_report.high:
            st.error("High risk")
            for item in result.risk_report.high: st.markdown(f"- **{item.title}** — {item.detail}")
        else:
            st.success("No high-risk items detected")
        if result.risk_report.medium:
            st.warning("Medium risk")
            for item in result.risk_report.medium: st.markdown(f"- **{item.title}** — {item.detail}")
        st.markdown("**Low risk / polish**")
        for item in result.risk_report.low: st.markdown(f"- **{item.title}** — {item.detail}")
    with tab3:
        st.header("Repo Plan")
        st.code(result.repo_plan.tree, language="text")
        for f in result.repo_plan.files: st.markdown(f"- `{f.path}` — {f.purpose}")
    with tab4:
        st.header("Iteration Roadmap")
        for i, step in enumerate(result.roadmap, start=1):
            st.markdown(f"### Step {i}: {step.title}")
            st.write(step.actions)
            st.caption(f"Success signal: {step.success_signal}")
    with tab5:
        st.header("Download generated scaffold")
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / project_slug
            write_repo_scaffold(result, out, project_slug=project_slug)
            zip_path = Path(tmp) / f"{project_slug}.zip"
            zip_directory(out, zip_path)
            st.download_button("Download repo zip", data=zip_path.read_bytes(), file_name=f"{project_slug}.zip", mime="application/zip")
        st.markdown("**Generated README preview**")
        st.code(result.generated_readme[:3500], language="markdown")
    with tab6:
        st.header("Agent Trace")
        for event in result.trace.events: st.markdown(f"- **{event.agent}**: {event.message}")
        st.download_button("Download audit JSON", data=json.dumps(result.model_dump(), indent=2).encode("utf-8"), file_name="medalmind-audit.json", mime="application/json")
elif run:
    st.warning("Paste some competition context first.")
else:
    st.info("Paste a Kaggle competition page/rules/discussions, then click the button.")
