# MkDocs Guide Assistant

A retrieval-augmented generation (RAG) assistant designed to help users explore the official MkDocs user guides. The application combines Google Gemini, FAISS, LangGraph and a Streamlit interface.

## 1. Chunking Method

The documentation is initially divided according to Markdown headings. Larger sections are then split into smaller passages using recursive character splitting with a chunk size of 1,100 characters and an overlap of 160 characters.

Heading-based splitting keeps related information together and preserves the context of each section. The chunk size provides enough space for explanations and configuration examples without including too much unrelated information. The overlap helps preserve information that might otherwise be lost at chunk boundaries.

The retrieved passages in the evaluation include relevant MkDocs documentation for the sample questions. However, the chunk size and overlap were not systematically compared with alternative settings.

## 2. Chunk Cleaning

The cleaning process removes HTML comments, image references, Markdown link destinations and admonition markers. Excessive blank lines are also normalized.

The purpose of cleaning is to reduce unnecessary formatting and noise while retaining useful documentation content, headings, link labels and configuration examples.

## 3. Embedding Model

Google Gemini Embedding 001 (`models/gemini-embedding-001`) is used to convert documentation passages and search queries into numerical vectors. Document embeddings use the `RETRIEVAL_DOCUMENT` task type, while query embeddings use `RETRIEVAL_QUERY`.

This model supports semantic retrieval, allowing the assistant to find related documentation even when a question uses different wording from the original text.

## 4. Vector Database and Distance Metric

FAISS is used to store and retrieve document vectors. The embeddings are normalized using L2 normalization, and an inner-product index (`IndexFlatIP`) is used to calculate similarity equivalent to cosine similarity.

The four most similar passages are returned for each retrieval request. FAISS provides an efficient local index without requiring a separate database server.

## 5. Sample Questions and Retrieved Context

The evaluation covers four categories of questions:

| Category | Sample question |
| --- | --- |
| Documentation only | How can I configure the Read the Docs theme in MkDocs? |
| Time only | What is the current date and time in Europe/Berlin? |
| Both tools | Show me how to configure the MkDocs copyright setting using the current year in Cairo. |
| No tools | Hello, what can you help me with? |

The retrieved passages include documentation filenames, headings, similarity scores and text content. The actual retrieved documentation is available in [evaluation/retrieved_context.md](evaluation/retrieved_context.md).

## 6. LangGraph Agent

The agent uses two tools:

- `search_mkdocs_docs(query)`: searches the indexed MkDocs documentation and returns relevant passages.
- `get_time(timezone)`: returns the current date and time in the specified IANA timezone.

The agent uses Google Gemini to decide whether a question requires either tool, both tools or a direct response. When tools are called, their results are returned to the assistant before it produces its final answer.

![Agent workflow](assets/workflow.png)

## 7. Agent Traces

The evaluation records tool names, tool arguments, tool responses and final answers.

The generated results are available in [evaluation/agent_traces.md](evaluation/agent_traces.md).

### Evaluation Results

| Test category | Expected tools | Observed tools | Result |
| --- | --- | --- | --- |
| Documentation only | `search_mkdocs_docs` | `search_mkdocs_docs` | PASS |
| Time only | `get_time` | `get_time` | PASS |
| Both tools | `search_mkdocs_docs`, `get_time` | `search_mkdocs_docs`, `get_time` | PASS |
| No tools | None | None | PASS |

All four recorded tests passed, resulting in a 100% tool-selection success rate for these test cases. The agent selected the expected tools and produced a final response for each question.

### Limitations

The evaluation uses only four sample questions, so the results do not establish general answer accuracy or reliability for all possible queries. Retrieval quality depends on the indexed documentation and chunking settings. The application also requires internet access and a valid Gemini API key, and API usage is subject to quota limits.

## Bonus 2 â€” Streamlit Application

The Streamlit interface allows users to enter questions, select predefined examples, view previous exchanges and inspect tool execution traces. The sidebar also includes a button to clear the displayed conversation.

The screenshot below shows the application running locally.

![Streamlit application home page](assets/website_home.png)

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

Create a `.env` file using `.env.example` and provide a valid Gemini API key. Keep the actual key private and do not commit `.env` to GitHub.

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