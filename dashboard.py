
"""Statistical visualizations for World Happiness Explorer."""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


def show_metrics(result, year):
    """Display key summary metrics."""

    report = result["cleaning_report"]

    summary = next(
        row for row in result["summary_statistics"]
        if row["year"] == year
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Countries / Regions",
        report["number_of_countries"],
    )

    col2.metric(
        "Total Observations",
        f'{report["cleaned_rows"]:,}',
    )

    col3.metric(
        f"Mean ({year})",
        f'{summary["mean"]:.3f}',
    )

    col4.metric(
        f"Median ({year})",
        f'{summary["median"]:.3f}',
    )


def show_summary(result, year):
    """Display descriptive statistics."""

    st.subheader(f"Descriptive Statistics — {year}")

    summary = next(
        row for row in result["summary_statistics"]
        if row["year"] == year
    )

    table = pd.DataFrame({
        "Statistic": [
            "Count",
            "Mean",
            "Standard deviation",
            "Minimum",
            "First quartile (Q1)",
            "Median",
            "Third quartile (Q3)",
            "Maximum",
        ],
        "Value": [
            summary["count"],
            summary["mean"],
            summary["std"],
            summary["min"],
            summary["q1"],
            summary["median"],
            summary["q3"],
            summary["max"],
        ],
    })

    st.dataframe(
        table.round(3),
        hide_index=True,
    )

    st.caption(
        "Each country or region receives equal weight. "
        "The mean is not population-weighted."
    )

    st.subheader("Summary Statistics by Year")

    yearly = pd.DataFrame(
        result["summary_statistics"]
    )

    st.dataframe(
        yearly.round(3),
        hide_index=True,
    )


def show_histogram(result, year):
    """Display precomputed histogram frequencies."""

    st.subheader(f"Happiness Distribution — {year}")

    histogram = next(
        row for row in result["histogram"]
        if row["year"] == year
    )

    bins = histogram["bins"]

    labels = [
        f'{item["lower"]}–{item["upper"]}'
        for item in bins
    ]

    counts = [
        item["count"]
        for item in bins
    ]

    centers = [
        (item["lower"] + item["upper"]) / 2
        for item in bins
    ]

    fig = go.Figure(
        go.Bar(
            x=centers,
            y=counts,
            width=1,
            text=counts,
            textposition="auto",
            customdata=labels,
            marker_color="#4C78A8",
            marker_line_color="white",
            marker_line_width=1,
            hovertemplate=(
                "Score: %{customdata}<br>"
                "Frequency: %{y}"
                "<extra></extra>"
            ),
        )
    )

    fig.update_layout(
        xaxis_title="Happiness Score",
        yaxis_title="Frequency",
        bargap=0,
        height=450,
    )

    fig.update_xaxes(
        range=[0, 10],
        dtick=1,
    )

    fig.update_yaxes(rangemode="tozero")

    st.plotly_chart(fig)

    st.caption(
        "Fixed intervals: [0, 1), [1, 2), ..., [9, 10]. "
        "Frequencies are calculated by the backend."
    )


def show_ranking(result, year):
    """Display top and bottom country rankings."""

    st.subheader(f"Country Ranking — {year}")

    ranking = next(
        row for row in result["country_ranking"]
        if row["year"] == year
    )

    max_n = min(
        len(ranking["top"]),
        len(ranking["bottom"]),
    )

    top_n = st.selectbox(
        "Number of countries",
        options=list(range(1, max_n + 1)),
        index=min(9, max_n - 1),
    )

    left, right = st.columns(2)

    for column, direction, title, color in [
        (
            left,
            "top",
            f"Top {top_n}",
            "#2A9D8F",
        ),
        (
            right,
            "bottom",
            f"Bottom {top_n}",
            "#E76F51",
        ),
    ]:

        with column:

            data = pd.DataFrame(
                ranking[direction][:top_n]
            )

            fig = px.bar(
                data,
                x="happiness",
                y="country",
                orientation="h",
                text="happiness",
                title=title,
                labels={
                    "happiness": "Happiness Score",
                    "country": "Country",
                },
                color_discrete_sequence=[color],
            )

            fig.update_traces(
                texttemplate="%{x:.3f}",
                textposition="auto",
            )

            fig.update_yaxes(
                autorange="reversed"
            )

            fig.update_xaxes(
                range=[0, 10]
            )

            fig.update_layout(
                height=450,
            )

            st.plotly_chart(fig)


def show_trends(result):
    """Display country-level happiness trends."""

    st.subheader("Happiness Trends by Country")

    countries = result["available_countries"]

    preferred = [
        "Taiwan",
        "Finland",
        "Japan",
        "United States",
    ]

    default = [
        name for name in preferred
        if name in countries
    ]

    if not default:
        default = countries[:1]

    selected = st.multiselect(
        "Select countries or regions",
        options=countries,
        default=default,
    )

    if not selected:
        st.info("Please select at least one country.")
        return

    data = pd.DataFrame(
        result["country_trends"]
    )

    years = list(range(
        min(result["available_years"]),
        max(result["available_years"]) + 1,
    ))

    fig = go.Figure()

    for country in selected:

        subset = data[
            data["country"] == country
        ].set_index("year")

        scores = subset["happiness"].reindex(years)

        values = [
            None if pd.isna(value) else float(value)
            for value in scores
        ]

        fig.add_trace(
            go.Scatter(
                x=years,
                y=values,
                mode="lines+markers",
                name=country,
                connectgaps=False,
            )
        )

    fig.update_layout(
        xaxis_title="Year",
        yaxis_title="Happiness Score",
        height=500,
        hovermode="x unified",
    )

    fig.update_yaxes(
        range=[0, 10]
    )

    fig.update_xaxes(
        dtick=1
    )

    st.plotly_chart(fig)

    st.caption(
        "Missing years are not interpolated. "
        "Gaps indicate unavailable observations."
    )


def show_boxplot(result):
    """Display precomputed yearly boxplot statistics."""

    st.subheader("Yearly Happiness Score Distribution")

    rows = result["yearly_boxplot"]

    years = [
        str(row["year"])
        for row in rows
    ]

    fig = go.Figure()

    fig.add_trace(
        go.Box(
            x=years,
            q1=[row["q1"] for row in rows],
            median=[row["median"] for row in rows],
            q3=[row["q3"] for row in rows],
            lowerfence=[
                row["lower_whisker"]
                for row in rows
            ],
            upperfence=[
                row["upper_whisker"]
                for row in rows
            ],
            name="Happiness",
            boxpoints=False,
            marker_color="#4C78A8",
            showlegend=False,
        )
    )

    outlier_years = []
    outlier_scores = []

    for row in rows:

        for value in row["outliers"]:

            outlier_years.append(
                str(row["year"])
            )

            outlier_scores.append(value)

    if outlier_scores:

        fig.add_trace(
            go.Scatter(
                x=outlier_years,
                y=outlier_scores,
                mode="markers",
                name="Outliers",
                marker={
                    "color": "#E76F51",
                    "size": 7,
                },
            )
        )

    fig.update_layout(
        xaxis_title="Year",
        yaxis_title="Happiness Score",
        height=500,
    )

    fig.update_xaxes(
        type="category",
        categoryorder="array",
        categoryarray=years,
    )

    fig.update_yaxes(
        range=[0, 10]
    )

    st.plotly_chart(fig)

    st.caption(
        "Quartiles, whiskers and outliers "
        "are calculated by the backend "
        "using the 1.5 × IQR rule."
    )


def show_cleaning_report(result):
    """Display data cleaning information."""

    report = result["cleaning_report"]

    with st.expander("Data Cleaning Report"):

        table = pd.DataFrame({
            "Item": [
                "Original rows",
                "Removed aggregates",
                "Removed missing scores",
                "Cleaned rows",
                "Countries / regions",
                "First year",
                "Last year",
            ],
            "Value": [
                report["original_rows"],
                report["removed_aggregates"],
                report["removed_missing"],
                report["cleaned_rows"],
                report["number_of_countries"],
                report["min_year"],
                report["max_year"],
            ],
        })

        st.dataframe(
            table,
            hide_index=True,
        )


def render_dashboard(result):
    """Render the complete analysis dashboard."""

    years = result["available_years"]

    year = st.sidebar.selectbox(
        "Select year",
        options=years,
        index=len(years) - 1,
    )

    show_metrics(result, year)

    show_cleaning_report(result)

    st.divider()

    tabs = st.tabs([
        "Summary Statistics",
        "Histogram",
        "Country Ranking",
        "Country Trends",
        "Yearly Boxplot",
    ])

    with tabs[0]:
        show_summary(result, year)

    with tabs[1]:
        show_histogram(result, year)

    with tabs[2]:
        show_ranking(result, year)

    with tabs[3]:
        show_trends(result)

    with tabs[4]:
        show_boxplot(result)
