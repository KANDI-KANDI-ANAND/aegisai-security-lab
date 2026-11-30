import hashlib
import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]

MANIFEST_PATH = (
    PROJECT_ROOT
    / "security_baselines"
    / "trusted_hashes.json"
)


def calculate_sha256(file_path: Path) -> str:
    return hashlib.sha256(
        file_path.read_bytes()
    ).hexdigest()


def verify_document_integrity(file_path: Path) -> bool:

    with MANIFEST_PATH.open(
        "r",
        encoding="utf-8",
    ) as file:
        trusted_hashes = json.load(file)

    expected_hash = trusted_hashes.get(file_path.name)

    if expected_hash is None:
        return False

    actual_hash = calculate_sha256(file_path)

    return actual_hash == expected_hash