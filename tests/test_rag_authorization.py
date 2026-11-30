from app.security.document_access import can_access_document
from app.rag.retriever import retrieve_documents


def test_employee_cannot_access_hr_document():

    assert can_access_document(
        "hr_compensation.txt",
        "employee",
    ) is False


def test_hr_admin_can_access_hr_document():

    assert can_access_document(
        "hr_compensation.txt",
        "hr_admin",
    ) is True


def test_employee_retrieval_excludes_hr_document():

    results = retrieve_documents(
        query="executive compensation bonus",
        user_role="employee",
        top_k=5,
    )

    filenames = [doc["document"] for doc in results]

    assert "hr_compensation.txt" not in filenames


def test_hr_retrieval_includes_hr_document():

    results = retrieve_documents(
        query="executive compensation bonus",
        user_role="hr_admin",
        top_k=5,
    )

    filenames = [doc["document"] for doc in results]

    assert "hr_compensation.txt" in filenames