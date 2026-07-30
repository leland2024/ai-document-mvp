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


def test_policy_expansion_identifies_source() -> None:
    response = client.post(
        "/api/drafts",
        json={"topic": "知识管理", "expansion_mode": "policy"},
    )
    assert response.status_code == 200
    assert "政策来源" in response.json()["content"]


def test_case_expansion_is_clearly_reference_only() -> None:
    response = client.post(
        "/api/drafts",
        json={"topic": "知识管理", "expansion_mode": "case"},
    )
    assert response.status_code == 200
    assert "参考案例" in response.json()["content"]
    assert "不代表本单位已经开展或发生" in response.json()["content"]
