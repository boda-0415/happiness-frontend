
"""Streamlit frontend for World Happiness Explorer."""

import hashlib
import json

import streamlit as st

from api_client import (
    BACKEND_URL,
    analyze_csv,
    check_health,
)
from dashboard import render_dashboard


st.set_page_config(
    page_title="World Happiness Explorer",
    page_icon="🌍",
    layout="wide",
)


# Initialize session state
if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None

if "file_id" not in st.session_state:
    st.session_state.file_id = None


st.title("🌍 World Happiness Explorer")

st.markdown(
    """
    An interactive exploratory data analysis
    application for the World Happiness dataset.

    Upload a CSV file and explore happiness scores
    across countries and years.
    """
)


# Check backend availability
backend_online = check_health()


with st.sidebar:

    st.header("Backend Status")

    if backend_online:
        st.success("Backend is online")
    else:
        st.error("Backend is offline")

    st.caption(BACKEND_URL)

    st.button("Refresh Status")

    st.divider()

    st.header("Data Input")

    uploaded_file = st.file_uploader(
        "Upload a World Happiness CSV file",
        type=["csv"],
    )

    # Identify the current uploaded file
    if uploaded_file is not None:

        file_content = uploaded_file.getvalue()

        current_file_id = (
            uploaded_file.name,
            hashlib.sha256(file_content).hexdigest(),
        )

    else:

        current_file_id = None

    # Clear old results when the uploaded file changes
    if current_file_id != st.session_state.file_id:

        st.session_state.analysis_result = None

        st.session_state.file_id = current_file_id

    if uploaded_file is not None:

        st.caption(
            f"File size: {uploaded_file.size:,} bytes"
        )

    run_analysis = st.button(
        "Run Analysis",
        type="primary",
        disabled=(
            uploaded_file is None
            or not backend_online
        ),
    )

    st.divider()

    st.header("Filters")


# Send the CSV to the backend
if run_analysis:

    st.session_state.analysis_result = None

    try:

        with st.spinner(
            "Analyzing happiness data..."
        ):

            result = analyze_csv(
                uploaded_file.name,
                uploaded_file.getvalue(),
            )

        st.session_state.analysis_result = result

        st.success(
            "Analysis completed successfully!"
        )

    except (ValueError, RuntimeError) as exc:

        st.error(str(exc))


# Display analysis results
if st.session_state.analysis_result is not None:

    result = st.session_state.analysis_result

    render_dashboard(result)

    st.divider()

    st.download_button(
        label="Download Analysis Results (JSON)",
        data=json.dumps(
            result,
            indent=2,
            ensure_ascii=False,
            allow_nan=False,
            sort_keys=True,
        ) + "\n",
        file_name="happiness_analysis.json",
        mime="application/json",
    )


elif uploaded_file is None:

    st.info(
        "Please upload a CSV file using the sidebar."
    )


else:

    st.info(
        "Click Run Analysis to analyze "
        "the uploaded CSV file."
    )


with st.sidebar:

    st.divider()

    st.header("About")

    st.write("3R Course Final Project")

    st.markdown(
        "[Data Source — Our World in Data]"
        "(https://ourworldindata.org/grapher/"
        "happiness-cantril-ladder)"
    )

    st.caption("Version 0.1.0")


st.divider()

st.caption(
    "World Happiness Explorer | "
    "Reproducible Exploratory Data Analysis"
)
