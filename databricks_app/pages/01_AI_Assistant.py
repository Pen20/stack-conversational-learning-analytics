import logging

import pandas as pd
import plotly.express as px
import streamlit as st

from services.genie_service import GenieService
from services.genie_parser import parse_genie_response

logger = logging.getLogger(__name__)

st.set_page_config(
    page_title="AI Assistant | STACK AI",
    page_icon="💬",
    layout="wide",
)

st.title("STACK AI Conversational Assistant")

st.caption(
    "Natural Language Analytics · Databricks Genie "
    "· Multi-turn Conversations"
)

st.info(
    "This research demonstration uses independently "
    "simulated assessment data and illustrative "
    "mathematical diagnostic cases. AI-generated "
    "interpretations require critical review."
)

DEFAULT_QUESTIONS = [
    "How many fictional students and assessment responses "
    "are available in this dataset?",

    "Which mathematical topic is the most challenging?",

    "What are the most prevalent mathematical errors?",

    "How are students distributed across performance groups?",

    "Explain transformation errors using illustrative "
    "mathematical examples.",

    "Which mathematical errors most frequently co-occur?",
]

# Session state

defaults = {
    "genie_conversation_id": None,
    "genie_messages": [],
    "genie_pending_question": None,
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


def reset_conversation():
    st.session_state.genie_conversation_id = None
    st.session_state.genie_messages = []
    st.session_state.genie_pending_question = None


def select_question(question):
    st.session_state.genie_pending_question = question


def load_query_result(service, parsed, query):

    result = service.get_query_result(
        conversation_id=parsed["conversation_id"],
        message_id=parsed["message_id"],
        attachment_id=query["attachment_id"],
    )

    statement = result.get("statement_response") or result

    manifest = statement.get("manifest") or {}
    schema = manifest.get("schema") or {}

    columns = [
        col.get("name")
        for col in schema.get("columns", [])
    ]

    result_data = statement.get("result") or {}
    rows = result_data.get("data_array")

    if rows is None or not columns:
        return None

    df = pd.DataFrame(rows, columns=columns)

    for column in df.columns:
        if df[column].notna().any():
            try:
                df[column] = pd.to_numeric(df[column])
            except (ValueError, TypeError):
                pass

    return df


def render_chart(df):

    if len(df) < 2:
        return

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    category_columns = [
        column for column in df.columns
        if column not in numeric_columns
    ]

    if category_columns and numeric_columns:

        fig = px.bar(
            df.head(30),
            x=category_columns[0],
            y=numeric_columns[0],
            color=numeric_columns[0],
            color_continuous_scale="Blues",
        )

        fig.update_layout(
            coloraxis_showscale=False,
            title="Automatic Result Visualization",
        )

        st.plotly_chart(fig, width="stretch")


def render_response(message):

    parsed = message["parsed"]

    for answer in parsed["answers"]:
        st.markdown(answer)

    if not parsed["answers"]:
        st.caption(
            "No textual answer was returned. "
            "Review the available query results."
        )

    for index, query in enumerate(parsed["queries"]):

        with st.expander(
            f"SQL Query {index + 1}",
            expanded=False,
        ):
            st.caption(query["description"])
            st.code(query["sql"], language="sql")

            if query["row_count"] is not None:
                st.caption(
                    f"Returned rows: {query['row_count']}"
                )

        table = message["tables"][index]

        if table is not None:
            st.dataframe(
                table,
                width="stretch",
                hide_index=True,
            )

            render_chart(table)

        else:
            st.caption(
                "Tabular results are unavailable "
                "for this query."
            )

    elapsed = parsed["response_time"]

    if elapsed is not None:
        st.caption(
            f"Powered by Databricks Genie "
            f"· Response time: {elapsed:.2f} seconds"
        )


# Sidebar

with st.sidebar:

    st.header("Conversation")

    st.button(
        "New Conversation",
        icon=":material/add:",
        on_click=reset_conversation,
        width="stretch",
    )

    st.divider()

    st.metric(
        "Questions Asked",
        sum(
            message["role"] == "user"
            for message in st.session_state.genie_messages
        ),
    )

    st.markdown("### About the Assistant")

    st.markdown("""
    - Natural Language to SQL
    - Contextual follow-up questions
    - Unity Catalog Gold tables
    - Interactive result exploration
    - Transparent SQL generation
    """)

    st.divider()

    st.caption(
        "Research prototype developed by "
        "Motognon Wastalas d'Assise Dogbalou."
    )


# Welcome screen

if not st.session_state.genie_messages:

    st.subheader("How can I help you explore your data?")

    st.markdown(
        "Ask questions about assessment performance, "
        "mathematical errors, student performance groups "
        "and illustrative diagnostic explanations."
    )

    st.markdown("#### Suggested questions")

    columns = st.columns(2)

    for index, question in enumerate(DEFAULT_QUESTIONS):

        with columns[index % 2]:

            st.button(
                question,
                key=f"initial_question_{index}",
                on_click=select_question,
                args=(question,),
                width="stretch",
            )


# Conversation history

for message in st.session_state.genie_messages:

    with st.chat_message(message["role"]):

        if message["role"] == "user":
            st.markdown(message["content"])

        else:
            render_response(message)


# Follow-up suggestions

if st.session_state.genie_messages:

    last_message = st.session_state.genie_messages[-1]

    if last_message["role"] == "assistant":

        suggestions = last_message["parsed"][
            "suggested_questions"
        ]

        if suggestions:

            with st.expander("Suggested follow-up questions"):

                for index, question in enumerate(suggestions):

                    st.button(
                        question,
                        key=f"followup_{index}",
                        on_click=select_question,
                        args=(question,),
                        width="stretch",
                    )


# Chat input

typed_question = st.chat_input(
    "Ask a question about the assessment data..."
)

question = (
    typed_question
    or st.session_state.genie_pending_question
)

if question and question.strip():

    st.session_state.genie_pending_question = None

    question = question.strip()

    st.session_state.genie_messages.append({
        "role": "user",
        "content": question,
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        try:

            with st.spinner("Genie is analyzing your question..."):

                service = GenieService()

                response = service.ask(
                    question=question,
                    conversation_id=(
                        st.session_state.genie_conversation_id
                    ),
                )

                parsed = parse_genie_response(response)

                if parsed["status"] != "COMPLETED":
                    raise RuntimeError(
                        f"Genie status: {parsed['status']}"
                    )

                st.session_state.genie_conversation_id = (
                    parsed["conversation_id"]
                )

                tables = []

                for query in parsed["queries"]:

                    try:
                        table = load_query_result(
                            service, parsed, query
                        )

                    except Exception:
                        logger.exception(
                            "Query result retrieval failed"
                        )
                        table = None

                    tables.append(table)

                message = {
                    "role": "assistant",
                    "parsed": parsed,
                    "tables": tables,
                }

                st.session_state.genie_messages.append(message)

            st.rerun()

        except Exception:
            logger.exception("Genie conversation failed")
            st.error(
                "Unable to complete the request. "
                "Please try again."
            )
