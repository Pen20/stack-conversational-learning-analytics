import streamlit as st
import plotly.express as px

from services.sql_service import execute_query

st.set_page_config(
    page_title="STACK AI Conversational Analytics",
    page_icon="📊",
    layout="wide",
)

@st.cache_data(ttl=300)
def load_overview():
    return execute_query("""
        SELECT *
        FROM stack_research.gold.assessment_overview
    """)

@st.cache_data(ttl=300)
def load_questions():
    return execute_query("""
        SELECT *
        FROM stack_research.gold.question_performance
        ORDER BY question
    """)

@st.cache_data(ttl=300)
def load_errors():
    return execute_query("""
        SELECT *
        FROM stack_research.gold.error_category_distribution
        ORDER BY prevalence_pct DESC
    """)

with st.sidebar:
    st.title("STACK AI")
    st.caption("Powered by Databricks")
    st.divider()

    st.markdown("### Technology Stack")
    st.markdown("""
    - Python & Streamlit
    - Databricks SQL
    - Delta Lake
    - Unity Catalog
    - Plotly
    """)

    if st.button("Refresh data"):
        st.cache_data.clear()
        st.rerun()

st.title("STACK AI Conversational Analytics")

st.markdown(
    "End-to-End Data Science, Lakehouse Engineering "
    "and Conversational Intelligence"
)

st.info(
    "This demonstration uses independently simulated "
    "assessment data. No confidential student records "
    "are used."
)

try:
    overview = load_overview().iloc[0]
    questions = load_questions()
    errors = load_errors().copy()
    errors["prevalence_pct"] = errors["prevalence_pct"].astype(float)
    errors["error_category"] = (
        errors["error_category"]
        .str.replace(r"_error$", "", regex=True)
        .str.replace("_", " ")
        .str.title()
    )

except Exception:
    st.error(
        "Unable to retrieve Databricks data. "
        "Check the connection and resource permissions."
    )
    st.stop()

st.subheader("Assessment Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Fictional Students",
    f"{int(overview['total_students']):,}"
)

c2.metric(
    "Assessment Records",
    f"{int(overview['total_responses']):,}"
)

c3.metric(
    "Mathematical Topics",
    int(overview["total_questions"])
)

c4.metric(
    "Mean Grade",
    f"{float(overview['mean_grade']):.1%}"
)

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("Question Performance")

    fig = px.bar(
        questions,
        x="question_topic",
        y="mean_grade",
        color="mean_grade",
        color_continuous_scale="Blues",
        labels={
            "question_topic": "Mathematical Topic",
            "mean_grade": "Mean Grade",
        },
    )

    fig.update_layout(
        coloraxis_showscale=False,
        xaxis_title=None,
    )

    fig.update_yaxes(range=[0, 1])

    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Newman Error Analysis")

    fig = px.bar(
        errors,
        x="prevalence_pct",
        y="error_category",
        orientation="h",
        text="prevalence_pct",
        color="prevalence_pct",
        color_continuous_scale="Oranges",
        labels={
            "prevalence_pct": "Prevalence (%)",
            "error_category": "Error Category",
        },
    )

    fig.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside",
    )

    fig.update_xaxes(range=[0, 100])

    fig.update_layout(
        coloraxis_showscale=False,
        yaxis={"categoryorder": "total ascending"},
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Error categories may overlap. Percentages are "
        "calculated among below-full-credit responses."
    )

st.divider()

st.subheader("Analytical Data Explorer")

tab1, tab2, tab3 = st.tabs([
    "Assessment Overview",
    "Question Performance",
    "Error Distribution",
])

with tab1:
    st.dataframe(
        overview.to_frame().T,
        use_container_width=True,
        hide_index=True,
    )

with tab2:
    st.dataframe(
        questions,
        use_container_width=True,
        hide_index=True,
    )

with tab3:
    st.dataframe(
        errors,
        use_container_width=True,
        hide_index=True,
    )

st.caption(
    "Developed by Motognon Wastalas d'Assise Dogbalou "
    "| Data Science & Artificial Intelligence"
)
