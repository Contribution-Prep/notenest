import os

os.environ.setdefault("NOTENEST_ENV", "test")

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from notenest.deps import store  # noqa: E402
from notenest.main import app  # noqa: E402


@pytest.fixture(autouse=True)
def clean_store():
    store.clear()
    yield
    store.clear()


@pytest.fixture
def client():
    return TestClient(app)
