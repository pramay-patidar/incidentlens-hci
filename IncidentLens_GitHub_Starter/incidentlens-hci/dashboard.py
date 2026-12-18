
import streamlit as st
from app import load_incidents, score_diagnosis
from ai_engine import analyze_incident, MODEL

st.set_page_config(
    page_title="IncidentLens",
    page_icon="🔍",
    layout="wide"
)

st.title("IncidentLens")
st.caption("Explainable AI for Banking IT Incident Diagnosis")
st.info("Development prototype — synthetic banking data only.")

# Store AI responses during the current session
if "ai_results" not in st.session_state:
    st.session_state.ai_results = {}

incidents = load_incidents()

# Sidebar
st.sidebar.header("Incident Selection")

incident = st.sidebar.selectbox(
    "Select an incident",
    incidents,
    format_func=lambda x: x["id"] + " - " + x["title"]
)

condition = st.sidebar.radio(
    "Interface mode",
    ["A", "B", "C"],
    format_func=lambda x: {
        "A": "Traditional",
        "B": "AI Assisted",
        "C": "Explainable AI"
    }[x]
)

source = st.sidebar.radio(
    "Recommendation source",
    ["Live Ollama", "Scripted practice"]
)

st.sidebar.caption("Local model: " + MODEL)

st.header(incident["title"])

left, right = st.columns(2)

# Display system logs
with left:
    st.subheader("System Logs")

    for log in incident["logs"]:
        message = log["id"] + ": " + log["text"]

        if "ERROR" in log["text"]:
            st.error(message)
        elif "WARN" in log["text"]:
            st.warning(message)
        else:
            st.text(message)

# Display diagnosis and AI recommendations
with right:
    st.subheader("Incident Analysis")

    if condition == "A":
        st.write("Analyze the logs independently.")

    else:
        if source == "Live Ollama":
            cache_key = MODEL + ":" + incident["id"]

            if cache_key not in st.session_state.ai_results:
                if st.button("Generate AI Analysis"):
                    try:
                        with st.spinner("Analyzing incident..."):
                            result = analyze_incident(incident)

                        st.session_state.ai_results[cache_key] = result

                    except Exception as e:
                        st.error("AI analysis failed: " + str(e))

            result = st.session_state.ai_results.get(cache_key)

            if result is None:
                st.info("Generate the AI analysis to continue.")
                st.stop()

            st.caption("Generated locally by " + MODEL)

        else:
            result = incident["mock_recommendation"]
            st.caption("Simulated recommendation — practice only")

        st.subheader("Suggested Root Cause")
        st.info(result["cause"])

        if condition == "C":
            st.subheader("Supporting Evidence")

            for log in incident["logs"]:
                if log["id"] in result["evidence_ids"]:
                    st.write(log["id"] + ": " + log["text"])

            st.subheader("AI Explanation")
            st.write(result["explanation"])

            if result.get("uncertainty"):
                st.subheader("Uncertainty")
                st.warning(result["uncertainty"])

    # Human diagnosis
    with st.form(
        key=f"diagnosis_{incident['id']}_{condition}_{source}"
    ):
        answer = st.radio(
            "Select your diagnosis",
            incident["options"],
            index=None
        )

        submitted = st.form_submit_button(
            "Submit Diagnosis"
        )

    if submitted:
        if answer is None:
            st.warning("Please select a diagnosis.")

        else:
            if score_diagnosis(incident, answer):
                st.success("Correct diagnosis!")
            else:
                st.error("Incorrect diagnosis.")

            st.write(
                "Expected root cause:",
                incident["ground_truth"]
            )
