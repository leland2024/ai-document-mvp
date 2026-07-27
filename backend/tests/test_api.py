from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["dify_mock_mode"] is True


def test_create_mock_draft() -> None:
    response = client.post(
        "/api/drafts",
        json={"topic": "数字化知识管理", "document_type": "项目方案", "requirements": "简洁务实"},
    )
    assert response.status_code == 200
    assert response.json()["source"] == "mock"
    assert "数字化知识管理" in response.json()["title"]
