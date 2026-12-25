def create_user_and_get_token(client):
    client.post(
        "/signup",
        json={"username": "testuser", "password": "testpassword"}
    )
    response = client.post(
        "/auth/login",
        json={"username": "testuser", "password": "testpassword"}
    )
    return response.json()["access_token"]

def test_create_todo(client):
    token = create_user_and_get_token(client)

    headers = {"Authorization": f"Bearer {token}"}

    response = client.post(
        "/todos/",
        json={"title": "Test Todo"},
        headers=headers
    )
    assert response.status_code == 201
    assert response.json()["title"] == "Test Todo"

def test_get_todos(client):
    token = create_user_and_get_token(client)

    headers = {"Authorization": f"Bearer {token}"}

    client.post(
        "/todos/",
        json={"title": "Test Todo"},
        headers=headers
    )

    response = client.get("/todos/", headers=headers)
    assert response.status_code == 200
    assert len(response.json()) ==1
    assert response.json()[0]["title"] == "Test Todo"

def test_get_todo_by_id(client):
    token = create_user_and_get_token(client)

    headers = {"Authorization": f"Bearer {token}"}

    create_response = client.post(
        "/todos/",
        json={"title": "Test Todo"},
        headers=headers
    )
    todo_id = create_response.json()["id"]

    response_get = client.get(f"/todos/{todo_id}", headers=headers)
    assert response_get.status_code == 200
    assert response_get.json()["id"] == todo_id
    assert response_get.json()["title"] == "Test Todo"

def test_update_todo(client):
    token = create_user_and_get_token(client)

    headers = {"Authorization": f"Bearer {token}"}

    create_response = client.post(
        "/todos/",
        json={"title": "Test Todo"},
        headers=headers
    )
    todo_id = create_response.json()["id"]

    response_update = client.put(
        f"/todos/{todo_id}",
        json={"title": "Updated Test Todo"},
        headers=headers
    )
    assert response_update.status_code == 200
    assert response_update.json()["id"] == todo_id
    assert response_update.json()["title"] == "Updated Test Todo"

def test_delete_todo(client):
    token = create_user_and_get_token(client)

    headers = {"Authorization": f"Bearer {token}"}

    create_response = client.post(
        "/todos/",
        json={"title": "Test Todo"},
        headers=headers
    )
    todo_id = create_response.json()["id"]

    response_delete = client.delete(f"/todos/{todo_id}", headers=headers)
    assert response_delete.status_code == 200

    response_get = client.get(f"/todos/{todo_id}", headers=headers)
    assert response_get.status_code == 404

def test_user_cannot_access_another_users_todo(client):
    token1 = create_user_and_get_token(client)

    headers1 = {"Authorization": f"Bearer {token1}"}

    create_response = client.post("/todos/", json={"title": "User1 Todo"}, headers=headers1)
    todo_id = create_response.json()["id"]

    client.post("/signup", json={"username": "testuser2", "password": "testpassword2"})
    response_login2 = client.post("/auth/login", json={"username": "testuser2", "password": "testpassword2"})
    token2 = response_login2.json()["access_token"]
    headers2 = {"Authorization": f"Bearer {token2}"}

    response_get = client.get(f"/todos/{todo_id}", headers=headers2)
    assert response_get.status_code == 404

def test_user_cannot_delete_another_users_todo(client):
    token1 = create_user_and_get_token(client)

    headers1 = {"Authorization": f"Bearer {token1}"}
    create_response = client.post("/todos/", json={"title": "User1 Todo"}, headers=headers1)
    todo_id = create_response.json()["id"]

    client.post("/signup", json={"username": "testuser2", "password": "testpassword2"})
    response_login2 = client.post("/auth/login", json={"username": "testuser2", "password": "testpassword2"})
    token2 = response_login2.json()["access_token"]
    headers2 = {"Authorization": f"Bearer {token2}"}

    response_delete = client.delete(f"/todos/{todo_id}", headers=headers2)
    assert response_delete.status_code == 404

    check_response = client.get(f"/todos/{todo_id}", headers=headers1)
    assert check_response.status_code == 200