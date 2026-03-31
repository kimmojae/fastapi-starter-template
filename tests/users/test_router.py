from httpx import AsyncClient


async def test_create_user(client: AsyncClient):
    response = await client.post("/api/v1/users/", json={"email": "test@example.com", "username": "testuser"})
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "test@example.com"
    assert data["username"] == "testuser"
    assert data["is_active"] is True


async def test_list_users(client: AsyncClient):
    await client.post("/api/v1/users/", json={"email": "user1@example.com", "username": "user1"})
    await client.post("/api/v1/users/", json={"email": "user2@example.com", "username": "user2"})

    response = await client.get("/api/v1/users/")
    assert response.status_code == 200
    assert len(response.json()) == 2


async def test_get_user(client: AsyncClient):
    create_response = await client.post("/api/v1/users/", json={"email": "test@example.com", "username": "testuser"})
    user_id = create_response.json()["id"]

    response = await client.get(f"/api/v1/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["username"] == "testuser"


async def test_get_user_not_found(client: AsyncClient):
    response = await client.get("/api/v1/users/999")
    assert response.status_code == 404


async def test_update_user(client: AsyncClient):
    create_response = await client.post("/api/v1/users/", json={"email": "test@example.com", "username": "testuser"})
    user_id = create_response.json()["id"]

    response = await client.patch(f"/api/v1/users/{user_id}", json={"username": "updated"})
    assert response.status_code == 200
    assert response.json()["username"] == "updated"


async def test_delete_user(client: AsyncClient):
    create_response = await client.post("/api/v1/users/", json={"email": "test@example.com", "username": "testuser"})
    user_id = create_response.json()["id"]

    response = await client.delete(f"/api/v1/users/{user_id}")
    assert response.status_code == 204

    response = await client.get(f"/api/v1/users/{user_id}")
    assert response.status_code == 404
