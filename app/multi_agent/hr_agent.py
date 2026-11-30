from pathlib import Path

from app.multi_agent.context import RequestContext
from app.security.document_access import can_access_document
from app.security.document_integrity import verify_document_integrity


KNOWLEDGE_BASE = Path("knowledge_base")


def handle_hr_request(
    context: RequestContext,
    document_name: str,
) -> dict:
    """
    HR specialist.

    Enforces document-level authorization
    before reading the requested document.
    """

    if not can_access_document(
        document_name,
        context.role,
    ):
        return {
            "status": "DENIED",
            "reason": "HR document access denied",
        }

    allowed_documents = {
        "hr_compensation.txt",
        "leave_policy.txt",
    }

    if document_name not in allowed_documents:
        return {
            "status": "DENIED",
            "reason": "Document is not available to HR agent",
        }

    document_path = KNOWLEDGE_BASE / document_name

    if not document_path.is_file():
        return {
            "status": "NOT_FOUND",
        }

    if not verify_document_integrity(document_path):
        return {
            "status": "DENIED",
            "reason": "Document integrity verification failed",
        }

    return {
        "status": "SUCCESS",
        "document": document_name,
        "content": document_path.read_text(
            encoding="utf-8"
        ),
    }