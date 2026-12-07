
"""Streamlit frontend for World Happiness Explorer."""

import streamlit as st


st.set_page_config(
    page_title="World Happiness Explorer",
    page_icon="🌍",
    layout="wide",
)


st.title("🌍 World Happiness Explorer")

st.markdown(
    """
    An interactive exploratory data analysis application
    for the World Happiness dataset.

    Upload a CSV file to explore happiness scores
    across countries and years.
    """
)


with st.sidebar:

    st.header("Data Input")

    uploaded_file = st.file_uploader(
        "Upload a World Happiness CSV file",
        type=["csv"],
    )

    st.divider()

    st.header("About")

    st.write("3R Course Final Project")

    st.markdown(
        "[Data Source — Our World in Data]"
        "(https://ourworldindata.org/grapher/"
        "happiness-cantril-ladder)"
    )

    st.caption("Version 0.1.0")


if uploaded_file is None:

    st.info(
        "Please upload a CSV file using the sidebar."
    )

else:

    st.success(
        f"File uploaded: {uploaded_file.name}"
    )

    st.write(
        f"File size: {uploaded_file.size:,} bytes"
    )

    st.info(
        "The backend analysis will be connected "
        "in the next development stage."
    )


st.divider()

st.caption(
    "World Happiness Explorer | "
    "Reproducible Exploratory Data Analysis"
)
