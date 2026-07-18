from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_batch():
    response = client.post(
        "/batches",
        json={
            "sample_id": "SAMPLE100",
            "batch_type": "Blood",
            "submitted_by": "Dr. Smith",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["sample_id"] == "SAMPLE100"
    assert data["status"] == "queued"


def test_validation_failure():
    response = client.post(
        "/batches",
        json={
            "sample_id": "",
            "batch_type": "Blood",
            "submitted_by": "Dr. Smith",
        },
    )

    assert response.status_code == 422


def test_invalid_status_transition():
    create = client.post(
        "/batches",
        json={
            "sample_id": "SAMPLE200",
            "batch_type": "DNA",
            "submitted_by": "Admin",
        },
    )

    batch_id = create.json()["id"]

    client.patch(
        f"/batches/{batch_id}/status",
        json={"status": "processing"},
    )

    client.patch(
        f"/batches/{batch_id}/status",
        json={"status": "completed"},
    )

    response = client.patch(
        f"/batches/{batch_id}/status",
        json={"status": "processing"},
    )

    assert response.status_code == 400
    assert "Cannot change status" in response.json()["detail"]