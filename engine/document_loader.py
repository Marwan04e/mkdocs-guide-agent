import re
from pathlib import Path

from langchain_text_splitters import (
    MarkdownHeaderTextSplitter,
    RecursiveCharacterTextSplitter,
)

ROOT = Path(__file__).resolve().parents[1]
DOCS_PATH = ROOT / "mkdocs" / "docs" / "user-guide"

CHUNK_SIZE = 1100
CHUNK_OVERLAP = 160


def clean_markdown(text):
    # Remove HTML comments
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)

    # Remove Markdown image references
    text = re.sub(r"!\[.*?\]\(.*?\)", "", text)

    # Keep link labels but remove destinations
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)

    # Remove admonition markers
    text = re.sub(
        r"(?m)^(\s*)(!!!|\?\?\?)\s+",
        r"\1",
        text,
    )

    # Normalize excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def load_passages():
    header_splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=[
            ("#", "Title"),
            ("##", "Section"),
            ("###", "Subsection"),
        ],
        strip_headers=False,
    )

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
    )

    passages = []

    for path in sorted(DOCS_PATH.glob("*.md")):
        raw_text = path.read_text(encoding="utf-8")
        cleaned = clean_markdown(raw_text)

        sections = header_splitter.split_text(cleaned)

        for section in sections:
            heading = " > ".join(section.metadata.values())

            chunks = text_splitter.split_text(
                section.page_content
            )

            for chunk in chunks:
                if chunk.strip():
                    passages.append({
                        "source": path.name,
                        "heading": heading,
                        "text": chunk,
                    })

    return passages


if __name__ == "__main__":
    passages = load_passages()

    print("Total passages:", len(passages))

    if passages:
        print("\nExample passage:")
        print(passages[0])