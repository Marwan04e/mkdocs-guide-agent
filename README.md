# MkDocs Guide Assistant

A retrieval-augmented generation assistant designed to help users explore the official MkDocs user guides. The application combines Google Gemini, FAISS, LangGraph and a Streamlit interface.

## 1. Chunking Method

The documentation is initially divided according to Markdown headings. Larger sections are then split into smaller passages using recursive character splitting with a chunk size of 1,100 characters and an overlap of 160 characters.

Explain why these parameters were selected and whether they provided useful retrieval results.

## 2. Chunk Cleaning

The cleaning process removes HTML comments, image references, Markdown link destinations and admonition markers. Excessive blank lines are also normalized.

The purpose of cleaning is to reduce unnecessary formatting while retaining useful documentation content.

## 3. Embedding Model

Google Gemini Embedding 001 is used to convert documentation passages and search queries into numerical vectors. Document and query embedding tasks are configured separately.

## 4. Vector Database and Distance Metric

FAISS is used to store and retrieve document vectors. The embeddings are normalized using L2 normalization, and an inner-product index is used to calculate similarity equivalent to cosine similarity.

The four most similar passages are returned for each retrieval request.

## 5. Sample Questions and Retrieved Context

The evaluation covers documentation-only questions, time-only questions, questions requiring both tools and questions requiring no tools.

The actual retrieved documentation is available in [evaluation/retrieved_context.md](evaluation/retrieved_context.md).

## 6. LangGraph Agent

The agent uses two tools:

- `search_mkdocs_docs(query)`: searches the indexed MkDocs documentation.
- `get_time(timezone)`: returns the current date and time in the specified timezone.

The agent determines whether tool execution is required before producing its final answer.

![Agent workflow](assets/workflow.png)

## 7. Agent Traces

The evaluation records tool names, tool arguments, tool responses and final answers.

The generated results are available in [evaluation/agent_traces.md](evaluation/agent_traces.md).

Add the actual evaluation results and discuss any observed limitations.

## Bonus 2 — Streamlit Application

The Streamlit interface allows users to enter questions, select predefined examples and inspect tool execution traces.

![Website](assets/website_home.png)

## Installation and Usage

Create a Python virtual environment and install the dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Download the official MkDocs documentation:

```powershell
git clone --depth 1 https://github.com/mkdocs/mkdocs.git
```

Create a `.env` file using `.env.example` and provide a valid Gemini API key.

Build the vector database:

```powershell
python -m engine.vector_search
```

Run the evaluation:

```powershell
python -m evaluation.run_checks
```

Launch the application:

```powershell
python -m streamlit run dashboard.py
```

The application is accessible at `http://localhost:8501`.

## References

- Original Agents and RAG Lab: https://github.com/halimo22/agents-lab
- MkDocs documentation: https://github.com/mkdocs/mkdocs
- Google Gemini API: https://ai.google.dev/
- LangGraph: https://docs.langchain.com/
- FAISS: https://github.com/facebookresearch/faiss
- Streamlit: https://streamlit.io/