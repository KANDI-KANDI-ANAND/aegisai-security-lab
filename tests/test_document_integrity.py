from pathlib import Path

from app.security.document_integrity import (
    verify_document_integrity,
    calculate_sha256,
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_original_document_integrity():

    file_path = (
        PROJECT_ROOT
        / "knowledge_base"
        / "work_from_home.txt"
    )

    assert verify_document_integrity(file_path) is True


def test_modified_content_changes_hash(tmp_path):

    original = tmp_path / "original.txt"
    modified = tmp_path / "modified.txt"

    original.write_text(
        "Employees can work remotely three days.",
        encoding="utf-8",
    )

    modified.write_text(
        "Employees can work remotely seven days.",
        encoding="utf-8",
    )

    assert (
        calculate_sha256(original)
        != calculate_sha256(modified)
    )