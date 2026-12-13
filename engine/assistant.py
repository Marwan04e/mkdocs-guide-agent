import os
from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage

from langgraph.graph import StateGraph, MessagesState, START
from langgraph.prebuilt import ToolNode, tools_condition

from engine.vector_search import retrieve

load_dotenv()


@tool
def search_mkdocs_docs(query: str) -> str:
    """Retrieve relevant MkDocs user-guide passages for a question."""

    results = retrieve(query)

    formatted = []

    for item in results:
        formatted.append(
            f"Source: {item['source']}\n"
            f"Heading: {item['heading']}\n"
            f"Similarity: {item['similarity']:.4f}\n"
            f"Content:\n{item['text']}"
        )

    return "\n\n---\n\n".join(formatted)


@tool
def get_time(timezone: str) -> str:
    """Return the current date and time in an IANA timezone,
    such as Africa/Cairo or Europe/London."""

    try:
        current = datetime.now(ZoneInfo(timezone))

        return current.strftime(
            "%A, %d %B %Y, %H:%M:%S %Z"
        )

    except ZoneInfoNotFoundError:
        return f"Invalid timezone: {timezone}"


TOOLS = [search_mkdocs_docs, get_time]

model = ChatGoogleGenerativeAI(
    model=os.environ["GEMINI_CHAT_MODEL"],
    temperature=0,
)

model_with_tools = model.bind_tools(TOOLS)

instructions = SystemMessage(content="""
You are a practical MkDocs documentation assistant.

For MkDocs-specific questions, retrieve documentation
using search_mkdocs_docs before answering.

For questions about the current date, year or time,
use get_time. Default to Africa/Cairo if no timezone
is specified.

If a question requires documentation and current time,
use both tools before giving the final answer.

For greetings and ordinary conversation, answer directly.

Mention relevant documentation filenames in technical
answers. Do not invent documentation or tool results.

If the retrieved material is insufficient, say so.
""")


def respond(state: MessagesState):
    reply = model_with_tools.invoke(
        [instructions] + state["messages"]
    )

    return {"messages": [reply]}


workflow = StateGraph(MessagesState)

workflow.add_node("assistant", respond)
workflow.add_node("tools", ToolNode(TOOLS))

workflow.add_edge(START, "assistant")

workflow.add_conditional_edges(
    "assistant",
    tools_condition,
)

workflow.add_edge("tools", "assistant")

agent = workflow.compile()


def ask(question):
    result = agent.invoke(
        {"messages": [HumanMessage(content=question)]},
        config={"recursion_limit": 12},
    )

    return result["messages"]


if __name__ == "__main__":
    while True:
        question = input("\nQuestion (or exit): ")

        if question.lower().strip() == "exit":
            break

        messages = ask(question)

        for message in messages:
            message.pretty_print()