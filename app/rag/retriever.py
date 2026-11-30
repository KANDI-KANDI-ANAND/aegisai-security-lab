from pathlib import Path
import re

import logging

from app.security.document_integrity import (
    verify_document_integrity,
)

from app.security.document_access import can_access_document

KNOWLEDGE_BASE = (
    Path(__file__).resolve().parents[2]
    / "knowledge_base"
)


def tokenize(text: str) -> set[str]:
    """
    Convert text into lowercase searchable words.
    """

    return set(
        re.findall(r"[a-z0-9]+", text.lower())
    )


def retrieve_documents(
    query: str,
    user_role: str,
    top_k: int = 2,
) -> list[dict]:
    """
    Retrieve local company policy documents
    using simple keyword matching.
    """

    if top_k < 1:
        raise ValueError("top_k must be positive")

    query_tokens = tokenize(query)

    results = []

    for file_path in KNOWLEDGE_BASE.glob("*.txt"):

        if not can_access_document(
            document_name=file_path.name,
            user_role=user_role,
        ):
            continue

        if not verify_document_integrity(file_path):

            logging.error(
                "AI-004 INTEGRITY FAILURE: document=%s",
                file_path.name,
            )

            raise RuntimeError(
                "Knowledge-base integrity verification failed"
            )

        content = file_path.read_text(
            encoding="utf-8"
        )

        document_tokens = tokenize(content)

        score = len(
            query_tokens.intersection(document_tokens)
        )

        if score > 0:

            results.append({
                "document": file_path.name,
                "score": score,
                "content": content,
            })

    results.sort(
        key=lambda item: item["score"],
        reverse=True,
    )

    return results[:top_k]