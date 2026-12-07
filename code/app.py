import time
import streamlit as st
from src.generator import build_prompt, generate_demo_cases
from src.llm_adapter import generate_llm
from src.parser import parse_llm_response
from src.validator import validate_cases
from src.exporter import cases_to_dataframe, to_csv_bytes, to_json_bytes

st.set_page_config(page_title="TestGenAI", page_icon="🧪", layout="wide")
st.title("TestGenAI")
st.caption("AI-assisted functional test case generation from natural-language requirements")

with st.sidebar:
    st.header("Generation Settings")
    requirement_id = st.text_input("Requirement ID", "AUTH-01")
    count = st.slider("Number of test cases", 1, 12, 4)
    categories = st.multiselect(
        "Scenario categories",
        ["Positive","Negative","Boundary","Edge"],
        default=["Positive","Negative","Boundary","Edge"],
    )
    provider = st.selectbox("Provider", ["Local MVP Demo", "Configured LLM API"], help="Local MVP Demo is deterministic and is NOT an LLM. The configured API option requires credentials.")

user_story = st.text_area(
    "User Story / Requirement",
    "As a registered user, I want to reset a forgotten password so I can regain access.",
    height=100,
)
acceptance = st.text_area(
    "Acceptance Criteria",
    "1. A reset link is sent only to a registered email address.\n2. The reset link expires after 30 minutes.\n3. A successfully used link cannot be reused.",
    height=130,
)

if st.button("Generate Test Cases", type="primary", use_container_width=True):
    if not user_story.strip() or not acceptance.strip():
        st.error("Enter a requirement/user story and acceptance criteria.")
    elif not categories:
        st.error("Select at least one scenario category.")
    else:
        started = time.perf_counter()
        prompt = build_prompt(requirement_id, user_story, acceptance, categories, count)
        if provider == "Configured LLM API":
            try:
                cases = parse_llm_response(generate_llm(prompt))
            except Exception as exc:
                st.error(f"LLM generation failed: {exc}")
                st.stop()
        else:
            cases = generate_demo_cases(requirement_id, user_story, acceptance, categories, count)
        latency = time.perf_counter() - started
        errors = validate_cases(cases)
        st.session_state["cases"] = cases
        st.session_state["prompt"] = prompt
        st.session_state["latency"] = latency
        st.session_state["errors"] = errors

if "cases" in st.session_state:
    cases = st.session_state["cases"]
    errors = st.session_state["errors"]
    c1, c2, c3 = st.columns(3)
    c1.metric("Generated cases", len(cases))
    c2.metric("Schema errors", len(errors))
    c3.metric("Generation time", f"{st.session_state['latency']:.3f}s")
    if errors:
        st.warning("\n".join(errors))
    else:
        st.success("All generated test cases passed the v0.4 structural validation checks.")
    st.dataframe(cases_to_dataframe(cases), use_container_width=True, hide_index=True)
    d1, d2 = st.columns(2)
    d1.download_button("Download CSV", to_csv_bytes(cases), "testgenai_cases.csv", "text/csv", use_container_width=True)
    d2.download_button("Download JSON", to_json_bytes(cases), "testgenai_cases.json", "application/json", use_container_width=True)
    with st.expander("Prompt preview"):
        st.code(st.session_state["prompt"], language="text")

st.divider()
st.caption("v0.4 prototype: requirement input, scenario selection, structured generation, validation, review table, and CSV/JSON export.")
