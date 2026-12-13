import streamlit as st

from engine.assistant import ask
from langchain_core.messages import AIMessage, ToolMessage

st.set_page_config(
    page_title="MkDocs Guide Assistant",
    page_icon="📘",
    layout="wide",
)

st.title("📘 MkDocs Guide Assistant")

st.caption(
    "Explore MkDocs documentation through an intelligent "
    "retrieval and tool-based assistant."
)

if "history" not in st.session_state:
    st.session_state.history = []

examples = {
    "Configure a theme":
        "How can I configure the Read the Docs theme?",

    "Check current time":
        "What is the current time in Europe/Berlin?",

    "Copyright settings":
        "Explain the MkDocs copyright setting and "
        "include the current year in Cairo.",
}

selected_question = None

with st.sidebar:
    st.header("Guide Assistant")
    st.write("Choose an example or enter your own question.")

    for label, question in examples.items():
        if st.button(label, use_container_width=True):
            selected_question = question

    st.divider()

    if st.button("Clear conversation", use_container_width=True):
        st.session_state.history = []
        st.rerun()

    st.divider()

    st.subheader("Technologies")
    st.write("Google Gemini")
    st.write("FAISS vector search")
    st.write("LangGraph")
    st.write("Streamlit")

    st.info("Knowledge source: MkDocs user guides")


def display_entry(entry):
    with st.chat_message("user"):
        st.write(entry["question"])

    with st.chat_message("assistant"):
        st.markdown(entry["answer"])

        with st.expander("View tool execution trace"):
            if entry["trace"]:
                for item in entry["trace"]:
                    st.code(item)
            else:
                st.write("No tools were required.")


for entry in st.session_state.history:
    display_entry(entry)


typed_question = st.chat_input(
    "Ask a question about MkDocs..."
)

question = selected_question or typed_question

if question:
    with st.spinner("Processing your question..."):
        try:
            messages = ask(question)

            trace = []

            for message in messages:
                if isinstance(message, AIMessage):
                    for call in message.tool_calls:
                        trace.append(
                            f"Tool: {call['name']}\n"
                            f"Arguments: {call['args']}"
                        )

                if isinstance(message, ToolMessage):
                    trace.append(
                        f"Tool response: {message.name}\n"
                        f"{message.content}"
                    )

            answer = messages[-1].content

            if not isinstance(answer, str):
                answer = messages[-1].text

            entry = {
                "question": question,
                "answer": answer,
                "trace": trace,
            }

            st.session_state.history.append(entry)

            st.rerun()

        except Exception as error:
            st.error(f"Request failed: {error}")