from fastapi.testclient import TestClient


def test_root(client: TestClient):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "AI Agent Workflow Platform API"}


def test_health_check(client: TestClient):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_create_workflow(client: TestClient):
    response = client.post(
        "/api/workflows/",
        json={"name": "Test Workflow", "description": "A test workflow"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test Workflow"
    assert data["description"] == "A test workflow"


def test_list_workflows(client: TestClient):
    client.post(
        "/api/workflows/",
        json={"name": "Test Workflow", "description": "A test workflow"},
    )
    response = client.get("/api/workflows/")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] >= 1


def test_get_workflow(client: TestClient):
    create_resp = client.post(
        "/api/workflows/",
        json={"name": "Test Workflow", "description": "A test workflow"},
    )
    workflow_id = create_resp.json()["id"]
    response = client.get(f"/api/workflows/{workflow_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Test Workflow"


def test_update_workflow(client: TestClient):
    create_resp = client.post(
        "/api/workflows/",
        json={"name": "Test Workflow", "description": "A test workflow"},
    )
    workflow_id = create_resp.json()["id"]
    response = client.put(
        f"/api/workflows/{workflow_id}",
        json={"name": "Updated Workflow"},
    )
    assert response.status_code == 200
    assert response.json()["name"] == "Updated Workflow"


def test_delete_workflow(client: TestClient):
    create_resp = client.post(
        "/api/workflows/",
        json={"name": "Test Workflow", "description": "A test workflow"},
    )
    workflow_id = create_resp.json()["id"]
    response = client.delete(f"/api/workflows/{workflow_id}")
    assert response.status_code == 200
    assert response.json()["message"] == "Workflow deleted successfully"


def test_create_agent(client: TestClient):
    response = client.post(
        "/api/agents/",
        json={"name": "Test Agent", "type": "llm"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test Agent"
    assert data["type"] == "llm"


def test_create_llm_config(client: TestClient):
    response = client.post(
        "/api/llm/configs",
        json={"provider": "openai", "model": "gpt-3.5-turbo", "api_key": "test-key"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["provider"] == "openai"
    assert data["model"] == "gpt-3.5-turbo"
