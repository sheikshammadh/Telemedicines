from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_appointment():
    response = client.post("/appointments/", json={
        "patient_id": 1,
        "doctor_id": 2,
        "status": "scheduled",
        "timestamp": "2025-08-03T10:00:00"
    })
    assert response.status_code in (200, 201)
    assert response.json()["status"] == "scheduled"

def test_list_appointments():
    response = client.get("/appointments/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
