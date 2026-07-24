from fastapi.testclient import TestClient

from src.app import activities, app


client = TestClient(app)


def test_unregister_participant_removes_email():
    activity_name = "Chess Club"
    original_participants = activities[activity_name]["participants"][:]

    response = client.delete(
        f"/activities/{activity_name}/unregister?email={original_participants[0]}"
    )

    assert response.status_code == 200
    assert original_participants[0] not in activities[activity_name]["participants"]

    activities[activity_name]["participants"] = original_participants
