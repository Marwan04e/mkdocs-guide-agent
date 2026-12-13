from pathlib import Path

from engine.assistant import ask
from langchain_core.messages import AIMessage, ToolMessage

OUTPUT = Path(__file__).resolve().parent

CASES = [
    (
        "Documentation only",
        "How can I configure the Read the Docs theme in MkDocs?",
        {"search_mkdocs_docs"},
    ),
    (
        "Time only",
        "What is the current date and time in Europe/Berlin?",
        {"get_time"},
    ),
    (
        "Both tools",
        "Show me how to configure the MkDocs copyright setting "
        "using the current year in Cairo.",
        {"search_mkdocs_docs", "get_time"},
    ),
    (
        "No tools",
        "Hello, what can you help me with?",
        set(),
    ),
]

trace_report = ["# Agent Evaluation"]
context_report = ["# Retrieved Documentation"]


for category, question, expected in CASES:
    print(f"\nRunning: {category}")

    messages = ask(question)
    observed = set()

    trace_report.append(
        f"\n## {category}\n\nQuestion: {question}\n"
    )

    context_report.append(
        f"\n## {category}\n\nQuestion: {question}\n"
    )

    retrieved_context = False

    for message in messages:

        if isinstance(message, AIMessage):
            for call in message.tool_calls:
                observed.add(call["name"])

                trace_report.append(
                    f"Tool: `{call['name']}`\n\n"
                    f"Arguments: `{call['args']}`\n"
                )

        if isinstance(message, ToolMessage):
            trace_report.append(
                f"Tool response ({message.name}):\n\n"
                f"{message.content}\n"
            )

            if message.name == "search_mkdocs_docs":
                retrieved_context = True
                context_report.append(
                    f"{message.content}\n"
                )

    if not retrieved_context:
        context_report.append(
            "No documentation retrieval was performed.\n"
        )

    trace_report.append(
        f"\nFinal answer:\n\n{messages[-1].content}\n"
    )

    passed = observed == expected

    trace_report.append(
        f"\nExpected tools: {sorted(expected)}\n\n"
        f"Observed tools: {sorted(observed)}\n\n"
        f"Result: {'PASS' if passed else 'FAIL'}\n"
    )

    print("Tools used:", sorted(observed))
    print("Result:", "PASS" if passed else "FAIL")


(OUTPUT / "agent_traces.md").write_text(
    "\n".join(trace_report),
    encoding="utf-8",
)

(OUTPUT / "retrieved_context.md").write_text(
    "\n".join(context_report),
    encoding="utf-8",
)

print("\nEvaluation reports saved.")