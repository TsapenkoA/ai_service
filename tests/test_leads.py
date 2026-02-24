import pytest
from fastapi import FastAPI, APIRouter
from fastapi.testclient import TestClient


router = APIRouter()

@router.post("/leads/")
def create_lead(lead: dict):
    return {**lead, "id": 1}


@router.post("/leads/{lead_id}/analyze")
def analyze_lead(lead_id: int):
    return {"activity_score": 50, "recommendation": "follow up"}


@router.post("/leads/{lead_id}/transfer")
def transfer_lead(lead_id: int, data: dict):
    if data.get("to_user_id") == 999:
        return {"error": "invalid user"}, 400
    return {"status": "transferred"}

app = FastAPI()
app.include_router(router)

client = TestClient(app)


def test_create_lead():
    data = {"name": "Alona", "email": "alona@example.com"}
    response = client.post("/leads/", json=data)
    assert response.status_code == 200
    result = response.json()
    assert result["name"] == "Alona"
    assert "id" in result


def test_ai_analyze_lead():
    response = client.post("/leads/1/analyze")
    assert response.status_code == 200
    result = response.json()
    assert "activity_score" in result
    assert "recommendation" in result


def test_transfer_lead_success():
    response = client.post("/leads/1/transfer", json={"to_user_id": 2})
    assert response.status_code == 200
    result = response.json()
    assert result["status"] == "transferred"


@router.post("/leads/{lead_id}/transfer")
def transfer_lead(lead_id: int, data: dict):
    if data.get("to_user_id") == 999:
        raise HTTPException(status_code=400, detail="invalid user")
    return {"status": "transferred"}
