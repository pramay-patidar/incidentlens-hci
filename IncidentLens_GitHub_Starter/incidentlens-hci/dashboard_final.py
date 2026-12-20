"""IncidentLens — local, synthetic-data HCI prototype.

Run with: python -m streamlit run dashboard.py
Keep app.py, data/incidents.json, ai_engine.py and (optionally) ai_engine_v2.py
in the existing project. Additional datasets are detected automatically.
No operational actions are performed and no participant data is collected.
"""
from importlib import import_module
from pathlib import Path

import streamlit as st
from app import load_incidents, score_diagnosis

ROOT = Path(__file__).resolve().parent
DATASETS = {
    "Starter practice (6 cases)": ROOT / "data" / "incidents.json",
    "Development benchmark (30 cases)": ROOT / "data" / "test_incidents.json",
    "Final benchmark (12 cases)": ROOT / "data" / "final_incidents.json",
}
ENGINES = {"V1 — original prompt": "ai_engine",
           "V2 — revised prompt": "ai_engine_v2"}
MODE_NAMES = {"A": "Traditional", "B": "AI-assisted",
              "C": "Explainable AI"}
ACCEPT = "Accept suggestion"
OVERRIDE = "Override suggestion"
INVESTIGATE = "Investigate further"
INDEPENDENT = "Submit independent diagnosis"
INSUFFICIENT = "Insufficient evidence"


def validate_result(case, result):
    """Validate structure, not factual correctness of model conclusions."""
    ids = result.get("evidence_ids")
    valid_ids = {log["id"] for log in case["logs"]}
    if result.get("cause") not in case["options"]:
        raise ValueError("The suggested cause is not an available diagnosis.")
    if (not isinstance(ids, list) or not ids
            or not all(isinstance(i, str) and i in valid_ids for i in ids)):
        raise ValueError("The explanation references invalid log IDs.")
    for field in ("explanation", "uncertainty"):
        if field in result and not isinstance(result[field], str):
            raise ValueError("Invalid " + field + " field.")
    if not result.get("explanation", "").strip():
        raise ValueError("No explanation was provided.")
    return result


def make_decision(case, action, answer, suggestion, reviewed, notes):
    """Validate an analyst's choice without treating the AI as ground truth."""
    if action == INVESTIGATE:
        if not notes.strip():
            raise ValueError("Describe at least one additional check or piece of evidence needed.")
        return {"action": action, "diagnosis": None, "notes": notes.strip()}
    if not reviewed:
        raise ValueError("Please confirm that you have reviewed the available logs.")
    if answer not in case["options"]:
        raise ValueError("Select a diagnosis before submitting.")
    if action == ACCEPT and (answer != suggestion or suggestion == INSUFFICIENT):
        raise ValueError("Accept a specific suggested cause, or investigate further.")
    if action == OVERRIDE and answer == suggestion:
        raise ValueError("Choose a different diagnosis when overriding the suggestion.")
    if action not in (ACCEPT, OVERRIDE, INDEPENDENT):
        raise ValueError("Select a review action.")
    return {"action": action, "diagnosis": answer, "notes": notes.strip()}


def severity(text):
    """Use a text label as well as color; severity is not causal proof."""
    words = text.upper().split()
    if "ERROR" in words:
        return "ERROR"
    if "WARN" in words or "WARNING" in words:
        return "WARNING"
    return "LOG"


def show_logs(case, cited_ids):
    st.subheader("System logs")
    if cited_ids:
        st.caption("AI-cited entries are marked in blue. They are not verified evidence.")
    for log in case["logs"]:
        level = severity(log["text"])
        cited = log["id"] in cited_ids
        label = f"{log['id']} · {level}"
        if cited:
            label += " · AI CITED"
        message = f"{label}\n\n{log['text']}"
        if cited:
            st.info(message)
        elif level == "ERROR":
            st.error(message)
        elif level == "WARNING":
            st.warning(message)
        else:
            st.text(f"{label}\n{log['text']}")


def show_review(case, condition, result, context_key):
    st.subheader("Your diagnosis")
    suggestion = result["cause"] if result else None
    if condition == "A":
        st.caption("Review the logs independently. Choose a diagnosis or defer.")
        actions = [INDEPENDENT, INVESTIGATE]
    elif suggestion == INSUFFICIENT:
        st.caption("The AI could not establish a cause. Investigate further or independently override.")
        actions = [INVESTIGATE, OVERRIDE]
    else:
        st.caption("The final decision belongs to you, not the model.")
        actions = [ACCEPT, OVERRIDE, INVESTIGATE]

    action = st.radio("Review decision", actions, index=None,
                      key="action_" + context_key)
    if action is None:
        st.info("Choose how to proceed.")
    else:
        with st.form("review_" + context_key + "_" + action):
            answer = None
            reviewed = False
            if action == ACCEPT:
                answer = suggestion
                st.write("Diagnosis to accept:", answer)
            elif action in (OVERRIDE, INDEPENDENT):
                options = [x for x in case["options"]
                           if action != OVERRIDE or x != suggestion]
                answer = st.radio("Select your diagnosis", options, index=None)
            if action == INVESTIGATE:
                notes = st.text_area(
                    "What additional evidence or check is needed?",
                    placeholder="e.g., inspect the upstream job exit status before deciding."
                )
            else:
                reviewed = st.checkbox(
                    "I reviewed the available system logs before making this decision."
                )
                notes = st.text_area("Reason for decision (optional)",
                                     placeholder="Which log entries support your decision?")
            submitted = st.form_submit_button("Submit decision")
        if submitted:
            try:
                record = make_decision(case, action, answer, suggestion, reviewed, notes)
                st.session_state.review_records[context_key] = record
            except ValueError as exc:
                st.warning(str(exc))

    # Keep only the latest submitted choice in this browser session. This is
    # a developer practice workflow, not a human-subject research instrument.
    record = st.session_state.review_records.get(context_key)
    if record:
        st.divider()
        st.markdown("**Last submitted decision**")
        st.write(record["action"])
        if record["diagnosis"] is None:
            st.info("Diagnosis deferred. Further investigation is required.")
        else:
            st.write("Analyst diagnosis:", record["diagnosis"])
            if score_diagnosis(case, record["diagnosis"]):
                st.success("Matches the synthetic case reference answer.")
            else:
                st.warning("Does not match the synthetic case reference answer.")
        if record["notes"]:
            st.write("Analyst notes:", record["notes"])
        with st.expander("Show practice reference answer"):
            st.write("Expected diagnosis:", case["ground_truth"])
            st.caption("Scenario reference label — not a real incident outcome.")
            if case.get("reference_evidence_ids"):
                st.write("Reference log IDs:", ", ".join(case["reference_evidence_ids"]))


def main():
    st.set_page_config(page_title="IncidentLens", page_icon="🔍", layout="wide")
    st.title("IncidentLens")
    st.caption("Human-centered AI for banking IT incident diagnosis")
    st.info("Synthetic-data prototype · No production systems or participant data.")
    for key in ("ai_results", "review_records"):
        if key not in st.session_state:
            st.session_state[key] = {}

    st.sidebar.header("Scenario")
    datasets = {name: path for name, path in DATASETS.items() if path.is_file()}
    if not datasets:
        st.error("No scenario data found. Expected data/incidents.json in the project.")
        st.stop()
    dataset = st.sidebar.selectbox("Dataset", list(datasets))
    try:
        incidents = load_incidents(datasets[dataset])
        if not incidents:
            raise ValueError("The selected dataset is empty.")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        st.error("Unable to load scenarios: " + str(exc))
        st.stop()
    incident = st.sidebar.selectbox(
        "Select incident", incidents,
        format_func=lambda x: x["id"] + " — " + x["title"]
    )
    condition = st.sidebar.radio("Interface mode", list(MODE_NAMES),
                                 format_func=MODE_NAMES.get)
    st.sidebar.caption("A: logs only · B: suggestion only · C: suggestion, cited logs and uncertainty")

    source = "Independent"
    engine_name = ""
    model_name = ""
    if condition != "A":
        source_options = ["Live Ollama"]
        if datasets[dataset].name == "incidents.json":
            source_options.append("Scripted practice")
        source = st.sidebar.radio("Recommendation source", source_options)
        if source == "Live Ollama":
            engines = {name: module for name, module in ENGINES.items()
                       if (ROOT / (module + ".py")).is_file()}
            if not engines:
                st.error("Missing ai_engine.py. Add the local AI engine to the project.")
                st.stop()
            engine_name = st.sidebar.selectbox("Prompt version", list(engines))
            model_name = "qwen2.5:3b-instruct"
            st.sidebar.caption("Expected local model: " + model_name)
        else:
            st.sidebar.caption("Scripted recommendations are deliberately imperfect practice examples.")

    st.header(incident["title"])
    st.caption(incident["id"] + " · " + MODE_NAMES[condition])
    left, right = st.columns([1, 1], gap="large")
    result = None
    result_key = "|".join((dataset, incident["id"], source, engine_name, model_name))
    context_key = result_key + "|" + condition

    with right:
        st.subheader("Incident analysis")
        if condition == "A":
            st.write("Analyze the logs without an AI recommendation.")
        elif source == "Scripted practice":
            result = validate_result(incident, incident["mock_recommendation"])
            st.caption("Source: scripted practice — not generated by a model")
        else:
            # B and C share the same cached response for a case and engine.
            # No automatic model call occurs when a user changes controls.
            if result_key not in st.session_state.ai_results:
                if st.button("Generate AI analysis", key="generate_" + result_key):
                    try:
                        with st.spinner("Analyzing incident locally..."):
                            engine = import_module(engines[engine_name])
                            if engine.MODEL != model_name:
                                raise ValueError("Unexpected model. Use the benchmarked model or update the dashboard model configuration.")
                            # Only the public incident inputs cross the AI boundary.
                            model_input = {k: incident[k] for k in
                                           ("id", "title", "logs", "options")}
                            result = validate_result(incident, engine.analyze_incident(model_input))
                        st.session_state.ai_results[result_key] = result
                    except Exception as exc:
                        st.error("AI analysis failed: " + str(exc))
                        st.caption("Check that Ollama is running and the local model is installed. Traditional mode remains available.")
            result = st.session_state.ai_results.get(result_key)
            if result is not None:
                st.caption(f"Source: local Ollama · {model_name} · {engine_name}")
            else:
                st.info("Generate an AI analysis to view the recommendation.")

        if result is not None:
            st.warning("Unverified AI suggestion — review the evidence and do not act on this recommendation automatically."
                       if source == "Live Ollama" else
                       "Unverified scripted suggestion — review the evidence.")
            st.markdown("**Suggested diagnosis**")
            if result["cause"] == INSUFFICIENT:
                st.warning("Insufficient evidence")
            else:
                st.info(result["cause"])
            if condition == "C":
                st.markdown("**AI-cited log entries**")
                st.write(", ".join(dict.fromkeys(result["evidence_ids"])))
                st.caption("A valid log ID does not establish that the log supports the suggested cause.")
                st.markdown("**AI explanation**")
                st.write(result["explanation"])
                st.markdown("**Model-reported uncertainty / further checks**")
                st.warning(result.get("uncertainty", "").strip() or
                           "No uncertainty statement was supplied. This does not establish confidence.")
                st.caption("Uncertainty is generated text, not a calibrated probability.")

        if condition == "A" or result is not None:
            show_review(incident, condition, result, context_key)

    with left:
        cited_ids = set(result["evidence_ids"]) if result and condition == "C" else set()
        show_logs(incident, cited_ids)

    st.divider()
    st.caption("Developer demonstration only. Decisions stay in the current Streamlit session. "
               "Switching modes on the same known case is not an independent usability trial.")


if __name__ == "__main__":
    main()
