import os
import json
import hashlib
import time
from pathlib import Path
from functools import lru_cache

import faiss
import numpy as np

from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

from engine.document_loader import load_passages

load_dotenv()

ROOT = Path(__file__).resolve().parents[1]
STORE = ROOT / "knowledge"

INDEX_FILE = STORE / "guide.index"
PASSAGES_FILE = STORE / "passages.json"
CHECKPOINT_FILE = STORE / "checkpoint.json"
META_FILE = STORE / "metadata.json"

MODEL = os.environ["GEMINI_EMBED_MODEL"]


@lru_cache(maxsize=1)
def embedding_model():
    return GoogleGenerativeAIEmbeddings(model=MODEL)


def build_index():
    STORE.mkdir(exist_ok=True)

    passages = load_passages()

    if not passages:
        raise RuntimeError("No MkDocs passages found.")

    texts = [
        f"{p['source']}\n{p['heading']}\n{p['text']}"
        for p in passages
    ]

    fingerprint = hashlib.sha256(
        (MODEL + json.dumps(texts)).encode("utf-8")
    ).hexdigest()

    vectors = []

    # Resume a previously interrupted embedding job
    if CHECKPOINT_FILE.exists():
        checkpoint = json.loads(
            CHECKPOINT_FILE.read_text(encoding="utf-8")
        )

        if checkpoint["fingerprint"] == fingerprint:
            vectors = checkpoint["vectors"]

    batch_size = 20

    for start in range(len(vectors), len(texts), batch_size):
        batch = texts[start:start + batch_size]

        while True:
            try:
                result = embedding_model().embed_documents(
                    batch,
                    task_type="RETRIEVAL_DOCUMENT",
                )

                vectors.extend(result)

                CHECKPOINT_FILE.write_text(
                    json.dumps({
                        "fingerprint": fingerprint,
                        "vectors": vectors,
                    }),
                    encoding="utf-8",
                )

                print(f"Embedded {len(vectors)} / {len(texts)}")

                # Small delay between requests
                time.sleep(3)

                break

            except Exception as error:
                error_text = str(error)

                if "429" in error_text or "RESOURCE_EXHAUSTED" in error_text:
                    print(
                        "Gemini embedding rate limit reached. "
                        "Waiting 50 seconds before retrying..."
                    )

                    time.sleep(50)
                else:
                    raise

    matrix = np.asarray(vectors, dtype="float32")

    faiss.normalize_L2(matrix)

    index = faiss.IndexFlatIP(matrix.shape[1])
    index.add(matrix)

    faiss.write_index(index, str(INDEX_FILE))

    PASSAGES_FILE.write_text(
        json.dumps(passages, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    META_FILE.write_text(
        json.dumps({"model": MODEL}),
        encoding="utf-8",
    )

    CHECKPOINT_FILE.unlink(missing_ok=True)

    print("Index created successfully.")
    print("Stored passages:", index.ntotal)


@lru_cache(maxsize=1)
def load_index():
    metadata = json.loads(
        META_FILE.read_text(encoding="utf-8")
    )

    if metadata["model"] != MODEL:
        raise RuntimeError("Embedding model changed. Rebuild index.")

    index = faiss.read_index(str(INDEX_FILE))

    passages = json.loads(
        PASSAGES_FILE.read_text(encoding="utf-8")
    )

    return index, passages


def retrieve(query, top_k=4):
    index, passages = load_index()

    vector = embedding_model().embed_query(
        query,
        task_type="RETRIEVAL_QUERY",
    )

    query_vector = np.asarray([vector], dtype="float32")
    faiss.normalize_L2(query_vector)

    scores, positions = index.search(query_vector, top_k)

    results = []

    for score, position in zip(scores[0], positions[0]):
        if position >= 0:
            results.append({
                **passages[position],
                "similarity": float(score),
            })

    return results


if __name__ == "__main__":
    build_index()