
import streamlit as st
from app import load_incidents, visible_case, score_diagnosis

st.set_page_config(
    page_title="IncidentLens",
    page_icon="🔍",
    layout="wide"
)

st.title("IncidentLens")
st.caption("Explainable AI for Banking IT Incident Diagnosis")

st.info("Practice prototype — synthetic data and simulated AI.")

# Load existing incident data
incidents = load_incidents()

# Sidebar navigation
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

# Retrieve information for the selected mode
view = visible_case(incident, condition)

st.header(view["title"])

left, right = st.columns(2)

with left:
    st.subheader("System Logs")

    for log in view["logs"]:
        message = log["id"] + ": " + log["text"]

        if "ERROR" in log["text"]:
            st.error(message)
        elif "WARN" in log["text"]:
            st.warning(message)
        else:
            st.text(message)

with right:
    st.subheader("Incident Analysis")

    if condition == "A":
        st.write("Analyze the logs independently.")

    if condition in ["B", "C"]:
        st.info(
            "Simulated recommendation: "
            + view["recommendation"]
        )

    if condition == "C":
        st.subheader("Supporting Evidence")

        for log in view["logs"]:
            if log["id"] in view["evidence_ids"]:
                st.write(log["id"] + ": " + log["text"])

        st.subheader("Explanation")
        st.write(view["explanation"])

    with st.form(
        key=f"diagnosis_{incident['id']}_{condition}"
    ):
        answer = st.radio(
            "Select your diagnosis",
            view["options"],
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

