import json
import anthropic
import streamlit as st
from llm import analyze

st.set_page_config(page_title="Resume Fit", layout="wide")
st.title("Resume Fit")
st.caption("Paste a resume and a job description to get a structured compatibility analysis.")

col_left, col_right = st.columns(2)

with col_left:
    resume = st.text_area(
        "Resume",
        height=420,
        placeholder="Paste the full resume text here...",
    )

with col_right:
    jd = st.text_area(
        "Job Description",
        height=420,
        placeholder="Paste the full job description here...",
    )

ready = bool(resume.strip() and jd.strip())
if st.button("Analyze", type="primary", disabled=not ready):
    st.session_state.pop("result", None)
    progress_placeholder = st.empty()
    try:
        def update_progress(chars: int) -> None:
            progress_placeholder.caption(f"Analyzing... {chars} characters received")

        st.session_state["result"] = analyze(resume, jd, on_progress=update_progress)
        progress_placeholder.empty()
    except anthropic.AuthenticationError:
        progress_placeholder.empty()
        st.error("Invalid API key. Check that ANTHROPIC_API_KEY is set correctly in Railway.")
    except anthropic.RateLimitError:
        progress_placeholder.empty()
        st.error("Rate limit hit. Wait a moment and try again.")
    except json.JSONDecodeError:
        progress_placeholder.empty()
        st.error("The model returned a response that could not be parsed as JSON. Try submitting again.")
    except anthropic.APIError as e:
        progress_placeholder.empty()
        st.error(f"Anthropic API error: {e}")

if "result" in st.session_state:
    result = st.session_state["result"]

    st.divider()

    # --- Score + Headline ---
    score_col, headline_col = st.columns([1, 4])
    with score_col:
        st.metric("Overall Score", f"{result['overall_score']} / 100")
    with headline_col:
        st.info(result["headline"])

    st.divider()

    # --- Strong Matches ---
    st.subheader("Strong Matches")
    for match in result.get("strong_matches", []):
        with st.expander(match["jd_requirement"]):
            st.write(f"**Evidence:** {match['resume_evidence']}")
            st.write(f"**Why it matters:** {match['strength']}")

    # --- Gaps ---
    st.subheader("Gaps")
    severity_icons = {"high": "🔴", "medium": "🟡", "low": "🟢"}
    for gap in result.get("gaps", []):
        icon = severity_icons.get(gap["severity"], "")
        label = f"{icon} {gap['jd_requirement']}  —  {gap['severity'].capitalize()} severity"
        with st.expander(label):
            st.write(f"**Mitigation:** {gap['mitigation']}")

    # --- Hidden Strengths ---
    st.subheader("Hidden Strengths")
    st.caption("Competencies in the resume that are undersold or mislabeled — and how to fix that.")
    for hs in result.get("hidden_strengths", []):
        with st.expander(hs["implicit_competency"]):
            st.write(f"**Evidence in resume:** {hs['evidence_in_resume']}")
            st.write(f"**Why it's hidden:** {hs['why_implicit']}")
            st.write(f"**Maps to JD requirement:** {hs['matches_jd_requirement']}")
            st.success(f"**Rewrite suggestion:** {hs['rewrite_suggestion']}")

    # --- Bullet Rewrites ---
    st.subheader("Bullet Rewrites")
    st.caption("Three high-impact rewrites optimized for this specific job description.")
    for i, bw in enumerate(result.get("bullet_rewrites", []), start=1):
        st.write(f"**{i}. Tied to:** {bw['tied_to_jd']}")
        orig_col, new_col = st.columns(2)
        with orig_col:
            st.markdown("**Before**")
            st.text(bw["original"])
        with new_col:
            st.markdown("**After**")
            st.text(bw["rewritten"])
        st.markdown("**Changes made:** " + " · ".join(bw["changes_made"]))
        if i < len(result["bullet_rewrites"]):
            st.divider()
