from fastapi.testclient import TestClient
import copy
import pytest

from src.app import app, activities


@pytest.fixture()
def client():
    """Provide a TestClient and restore the in-memory `activities` after each test.

    Arrange: Make a deep copy of `activities`.
    Act: yield a TestClient for the app.
    Assert/Cleanup: restore the original `activities` mapping.
    """
    original = copy.deepcopy(activities)
    with TestClient(app) as c:
        yield c

    # Restore original state to keep tests isolated
    activities.clear()
    activities.update(original)
