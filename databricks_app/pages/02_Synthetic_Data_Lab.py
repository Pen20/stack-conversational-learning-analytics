import json

import pandas as pd
import plotly.express as px
import streamlit as st

from services.synthetic_service import (
    CATEGORIES,
    QUESTIONS,
    load_metadata,
    load_demo_dataset,
    load_diagnostics,
    generate_dataset,
    validate_dataset,
    error_profile,
    question_profile,
)


st.set_page_config(
    page_title="Synthetic Data Lab | STACK AI",
    page_icon="🧪",
    layout="wide",
)

st.title("Synthetic Data Lab")

st.caption(
    "Probabilistic Simulation · Data Engineering "
    "· Statistical Profiling · Data Quality"
)

st.info(
    "All datasets in this laboratory are independently "
    "simulated. No institutional student records or "
    "models trained on confidential data are used."
)


if "synthetic_dataset" not in st.session_state:
    st.session_state.synthetic_dataset = load_demo_dataset()

if "synthetic_seed" not in st.session_state:
    st.session_state.synthetic_seed = 42


with st.sidebar:

    st.header("Dataset Configuration")

    n_students = st.slider(
        "Number of fictional students",
        min_value=100,
        max_value=5000,
        value=500,
        step=100,
    )

    seed = st.number_input(
        "Random seed",
        min_value=0,
        max_value=2147483647,
        value=42,
        step=1,
    )

    st.metric(
        "Expected assessment records",
        n_students * len(QUESTIONS),
    )

    if st.button(
        "Generate Dataset",
        type="primary",
        width="stretch",
    ):
        with st.spinner("Generating artificial data..."):

            st.session_state.synthetic_dataset = (
                generate_dataset(
                    n_students=int(n_students),
                    seed=int(seed),
                )
            )

            st.session_state.synthetic_seed = int(seed)

        st.success("Dataset generated successfully.")

    if st.button(
        "Restore Original Demo",
        width="stretch",
    ):
        st.session_state.synthetic_dataset = load_demo_dataset()
        st.session_state.synthetic_seed = 42

    st.divider()

    st.caption(
        "Generated datasets remain local to this session. "
        "They do not overwrite Databricks tables."
    )


df = st.session_state.synthetic_dataset

c1, c2, c3, c4 = st.columns(4)

c1.metric("Assessment Records", f"{len(df):,}")
c2.metric("Fictional Students", df.student_id.nunique())
c3.metric("Mathematical Questions", df.question.nunique())
c4.metric("Mean Grade", f"{df.grade.mean():.2%}")

st.caption(
    f"Active dataset seed: {st.session_state.synthetic_seed}"
)

explorer, generator, quality, diagnostics, export = st.tabs([
    "Dataset Explorer",
    "Generation Method",
    "Data Quality",
    "Diagnostic Cases",
    "Export",
])


with explorer:

    st.subheader("Assessment Data Explorer")

    selected_questions = st.multiselect(
        "Filter by question",
        options=sorted(df.question.unique()),
        default=sorted(df.question.unique()),
    )

    filtered = df[
        df.question.isin(selected_questions)
    ]

    st.dataframe(
        filtered,
        width="stretch",
        hide_index=True,
        height=350,
    )

    st.caption(
        f"Displaying {len(filtered):,} assessment records."
    )

    if not filtered.empty:

        left, right = st.columns(2)

        with left:

            distribution = (
                filtered.grade.value_counts()
                .sort_index()
                .rename_axis("Grade")
                .reset_index(name="Responses")
            )

            fig = px.bar(
                distribution,
                x="Grade",
                y="Responses",
                text_auto=True,
                title="Grade Distribution",
                color_discrete_sequence=["#2563eb"],
            )

            st.plotly_chart(fig, width="stretch")

        with right:

            profile = error_profile(filtered)

            fig = px.bar(
                profile,
                x="Prevalence (%)",
                y="Error category",
                orientation="h",
                text_auto=".1f",
                title="Mathematical Error Prevalence",
                color_discrete_sequence=["#f97316"],
            )

            fig.update_layout(
                yaxis={"categoryorder": "total ascending"}
            )

            fig.update_xaxes(range=[0, 100])

            st.plotly_chart(fig, width="stretch")

            st.caption(
                "Denominator: responses below full credit. "
                "Multiple error categories may occur "
                "in the same response."
            )

        st.subheader("Question-Level Performance")

        performance = question_profile(filtered)

        fig = px.bar(
            performance,
            x="question_topic",
            y="difficulty_index",
            color="difficulty_index",
            color_continuous_scale="Blues",
            title="Question Difficulty Index",
        )

        fig.update_yaxes(range=[0, 1])

        st.plotly_chart(fig, width="stretch")

        st.dataframe(
            performance.round(4),
            width="stretch",
            hide_index=True,
        )


with generator:

    st.subheader("Probabilistic Generation Framework")

    st.markdown("""
    The independent simulation combines:

    1. A persistent latent ability for each fictional student.
    2. Illustrative question difficulty parameters.
    3. Logistic achievement probabilities.
    4. Binomial grade generation.
    5. Grade-dependent mathematical error counts.
    6. Weighted sampling of Newman's error categories.
    """)

    st.markdown("#### Latent student ability")

    st.latex(r"\theta_i \sim \mathcal{N}(0,1)")

    st.markdown("#### Probability of achievement")

    st.latex(
        r"p_{ij}=\frac{1}{1+\exp(-(\theta_i-b_j))}"
    )

    st.markdown("#### Simulated assessment grade")

    st.latex(
        r"G_{ij}=\frac{X_{ij}}{4},"
        r"\quad X_{ij}\sim\mathrm{Binomial}(4,p_{ij})"
    )

    st.markdown("#### Error count for below-full-credit responses")

    st.latex(
        r"E_{ij}=1+\mathrm{Binomial}"
        r"(3,0.65(1-G_{ij})),\quad G_{ij}<1"
    )

    st.caption(
        "These parameters are illustrative design choices, "
        "not estimates fitted to real student data."
    )

    st.subheader("Question Parameters")

    parameters = pd.DataFrame([
        {
            "Question": question,
            "Topic": config["topic"],
            "Latent difficulty": config["difficulty"],
        }
        for question, config in QUESTIONS.items()
    ])

    st.dataframe(
        parameters,
        width="stretch",
        hide_index=True,
    )

    weights = pd.DataFrame(
        {
            question: config["error_weights"]
            for question, config in QUESTIONS.items()
        },
        index=CATEGORIES,
    ).T

    fig = px.imshow(
        weights,
        text_auto=".2f",
        color_continuous_scale="Blues",
        title="Illustrative Error Sampling Weights",
        aspect="auto",
    )

    st.plotly_chart(fig, width="stretch")


with quality:

    st.subheader("Automated Data Validation")

    checks = validate_dataset(df)

    passed = int(checks["Passed"].sum())
    total = len(checks)

    a, b, c = st.columns(3)

    a.metric("Validation Checks", total)
    b.metric("Passed", passed)
    c.metric("Validation Rate", f"{passed / total:.0%}")

    st.progress(passed / total)

    if passed == total:
        st.success("All structural validation checks passed.")
    else:
        st.error("One or more validation checks failed.")

    st.dataframe(
        checks,
        width="stretch",
        hide_index=True,
    )

    st.caption(
        "Structural validity does not establish empirical "
        "representativeness or pedagogical validity."
    )


with diagnostics:

    st.subheader("Illustrative Mathematical Diagnostic Cases")

    diagnostic_df = load_diagnostics()

    st.metric(
        "Illustrative Diagnostic Cases",
        len(diagnostic_df),
    )

    st.warning(
        "These separately authored diagnostic cases are "
        "not linked to the simulated assessment responses "
        "and remain pending expert validation."
    )

    st.dataframe(
        diagnostic_df,
        width="stretch",
        hide_index=True,
    )


with export:

    st.subheader("Export Artificial Dataset")

    st.write(
        "Download the active dataset for reproducible "
        "experiments or Lakehouse ingestion."
    )

    left, right = st.columns(2)

    with left:

        st.download_button(
            "Download CSV",
            data=df.to_csv(index=False).encode("utf-8"),
            file_name="stack_artificial_assessments.csv",
            mime="text/csv",
            width="stretch",
        )

    with right:

        st.download_button(
            "Download Parquet",
            data=df.to_parquet(index=False),
            file_name="stack_artificial_assessments.parquet",
            mime="application/octet-stream",
            width="stretch",
        )

    metadata = load_metadata()

    metadata.update({
        "random_seed": st.session_state.synthetic_seed,
        "students": int(df.student_id.nunique()),
        "questions": int(df.question.nunique()),
        "records": len(df),
        "full_credit_records": int((df.grade == 1).sum()),
        "below_full_credit_records": int((df.grade < 1).sum()),
    })

    st.download_button(
        "Download Dataset Metadata",
        data=json.dumps(metadata, indent=2),
        file_name="dataset_metadata.json",
        mime="application/json",
        width="stretch",
    )

    st.json(metadata, expanded=False)


st.divider()

st.caption(
    "STACK AI Conversational Analytics | "
    "Motognon Wastalas d'Assise Dogbalou"
)
