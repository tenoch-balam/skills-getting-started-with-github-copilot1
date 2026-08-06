"""Tests for the activities API using the AAA (Arrange-Act-Assert) pattern.

Each test follows the pattern:
 - Arrange: prepare inputs and state
 - Act: perform request through the `client` fixture
 - Assert: verify response and side effects
"""


def test_get_activities(client):
    # Arrange: none (use initial state)

    # Act
    resp = client.get("/activities")

    # Assert
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, dict)
    assert "Chess Club" in data


def test_post_signup_success(client):
    # Arrange
    activity = "Chess Club"
    email = "new_student@mergington.edu"

    # Act
    resp = client.post(f"/activities/{activity}/signup", params={"email": email})

    # Assert
    assert resp.status_code == 200
    assert email in resp.json().get("message", "")
    # Confirm participant was added
    assert email in client.get("/activities").json()[activity]["participants"]


def test_post_signup_already_registered(client):
    # Arrange
    activity = "Chess Club"
    existing_email = "michael@mergington.edu"

    # Act
    resp = client.post(f"/activities/{activity}/signup", params={"email": existing_email})

    # Assert
    assert resp.status_code == 400
    assert resp.json().get("detail") == "Student is already signed up for this activity"


def test_post_signup_unknown_activity(client):
    # Arrange
    activity = "Nonexistent Club"
    email = "someone@mergington.edu"

    # Act
    resp = client.post(f"/activities/{activity}/signup", params={"email": email})

    # Assert
    assert resp.status_code == 404
    assert resp.json().get("detail") == "Activity not found"


def test_delete_remove_participant_success(client):
    # Arrange
    activity = "Chess Club"
    email = "michael@mergington.edu"

    # Act
    resp = client.delete(f"/activities/{activity}/participants", params={"email": email})

    # Assert
    assert resp.status_code == 200
    assert email in resp.json().get("message", "")
    assert email not in client.get("/activities").json()[activity]["participants"]


def test_delete_participant_not_found(client):
    # Arrange
    activity = "Chess Club"
    email = "ghost@mergington.edu"

    # Act
    resp = client.delete(f"/activities/{activity}/participants", params={"email": email})

    # Assert
    assert resp.status_code == 404
    assert resp.json().get("detail") == "Participant not found"
