import os
import tempfile
from pathlib import Path

import pytest


# --------------------------------------------------
# 1. Create an isolated temporary test directory
# --------------------------------------------------

_test_directory = tempfile.TemporaryDirectory(
    prefix="aegisai-tests-"
)

_test_database = (
    Path(_test_directory.name) / "test_aegisai.db"
)


# --------------------------------------------------
# 2. Configure test environment BEFORE app imports
# --------------------------------------------------

os.environ["AEGISAI_DATABASE_URL"] = (
    f"sqlite:///{_test_database.as_posix()}"
)

os.environ["AEGISAI_LAB_MODE"] = "secure"
os.environ["AEGISAI_MCP_LAB_MODE"] = "secure"
os.environ["AEGISAI_INJECTION_MODE"] = "clean"
os.environ["AEGISAI_TOOL_OUTPUT_POLICY"] = "strict"

os.environ["AEGISAI_JWT_SECRET"] = (
    "test-only-secret-not-for-production-"
    "aegisai-regression-suite"
)


# --------------------------------------------------
# 3. Import database components after configuration
# --------------------------------------------------

from app.database import engine, SessionLocal, Base
from app.seed import seed_database


# --------------------------------------------------
# 4. Initialize and seed database once per test run
# --------------------------------------------------

@pytest.fixture(scope="session", autouse=True)
def initialize_test_database():

    seed_database()

    yield

    engine.dispose()

    _test_directory.cleanup()