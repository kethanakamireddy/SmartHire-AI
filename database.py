
import streamlit as st
from datetime import datetime, timezone


# Initialize Session History
def initialize_database():

    if "analysis_history" not in st.session_state:

        st.session_state["analysis_history"] = []


# Save Analysis
def save_analysis(filename, score, matched, missing):

    initialize_database()

    record = (
        len(st.session_state["analysis_history"]) + 1,
        filename,
        score,
        ", ".join(matched),
        ", ".join(missing),
        datetime.now(timezone.utc).strftime(
            "%Y-%m-%d %H:%M:%S UTC"
        )
    )

    st.session_state["analysis_history"].insert(
        0,
        record
    )


# Retrieve User History
def get_history():

    initialize_database()

    return st.session_state["analysis_history"]
