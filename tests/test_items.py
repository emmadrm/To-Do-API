def create_user_and_get_token(client):
    client.post("/signup/", json={"username": "testuser", "password": "testpassword"})
    response = client.post("/auth/login/", json={"username": "testuser", "password": "testpassword"})
    return response.json()["access_token"]

def test_create_item(client):
    token = create_user_and_get_token(client)
    headers = {"Authorization": f"Bearer {token}"}

    todo_response = client.post("/todos/", json={"title": "Test Todo"}, headers=headers)
    todo_id = todo_response.json()["id"]

    response = client.post(f"/todos/{todo_id}/items/", json={"title": "Test Item"}, headers=headers)
    assert response.status_code == 201
    assert response.json()["title"] == "Test Item"
    assert response.json()["todo_id"] == todo_id
    assert response.json()["done"] is False

def test_get_item(client):
    token = create_user_and_get_token(client)
    headers = {"Authorization": f"Bearer {token}"}

    todo_response = client.post("/todos/", json={"title": "Test Todo"}, headers=headers)
    todo_id = todo_response.json()["id"]

    item_response = client.post(f"/todos/{todo_id}/items/", json={"title": "Test Item"}, headers=headers)
    item_id = item_response.json()["id"]

    response = client.get(f"/todos/{todo_id}/items/{item_id}", headers=headers)
    assert response.status_code == 200
    assert response.json()["id"] == item_id
    assert response.json()["title"] == "Test Item"
    assert response.json()["todo_id"] == todo_id

def test_update_item(client):
    token = create_user_and_get_token(client)
    headers = {"Authorization": f"Bearer {token}"}

    todo_response = client.post("/todos/", json={"title": "Test Todo"}, headers=headers)
    todo_id = todo_response.json()["id"]

    item_response = client.post(f"/todos/{todo_id}/items/", json={"title": "Test Item"}, headers=headers)
    item_id = item_response.json()["id"]

    response = client.put(f"/todos/{todo_id}/items/{item_id}", json={"title": "Updated Item", "done": True}, headers=headers)
    assert response.status_code == 200
    assert response.json()["title"] == "Updated Item"
    assert response.json()["done"] is True
    assert response.json()["id"] == item_id

def test_delete_item(client):
    token = create_user_and_get_token(client)
    headers = {"Authorization": f"Bearer {token}"}

    todo_response = client.post("/todos/", json={"title": "Test Todo"}, headers=headers)
    todo_id = todo_response.json()["id"]

    item_response = client.post(f"/todos/{todo_id}/items/", json={"title": "Test Item"}, headers=headers)
    item_id = item_response.json()["id"]

    response = client.delete(f"/todos/{todo_id}/items/{item_id}", headers=headers)
    assert response.status_code == 200

    get_response = client.get(f"/todos/{todo_id}/items/{item_id}", headers=headers)
    assert get_response.status_code == 404

def test_user_cannot_access_other_users_items(client):
    token1 = create_user_and_get_token(client)
    headers1 = {"Authorization": f"Bearer {token1}"}

    todo_response1 = client.post("/todos/", json={"title": "Test Todo 1"}, headers=headers1)
    todo_id1 = todo_response1.json()["id"]

    item_response1 = client.post(f"/todos/{todo_id1}/items/", json={"title": "Test Item 1"}, headers=headers1)
    item_id1 = item_response1.json()["id"]

    client.post("/signup/", json={"username": "testuser2", "password": "testpassword2"})
    login_response2 = client.post("/auth/login/", json={"username": "testuser2", "password": "testpassword2"})
    token2 = login_response2.json()["access_token"]
    headers2 = {"Authorization": f"Bearer {token2}"}

    response = client.get(f"/todos/{todo_id1}/items/{item_id1}", headers=headers2)
    assert response.status_code == 404

def test_user_cannot_modify_other_users_items(client):
    token1 = create_user_and_get_token(client)
    headers1 = {"Authorization": f"Bearer {token1}"}

    todo_response = client.post("/todos/", json={"title": "Test Todo "}, headers=headers1)
    todo_id = todo_response.json()["id"]

    item_response = client.post(f"/todos/{todo_id}/items/", json={"title": "Test Item"}, headers=headers1)
    item_id = item_response.json()["id"]

    client.post("/signup/", json={"username": "testuser2", "password": "testpassword2"})
    login_response2 = client.post("/auth/login/", json={"username": "testuser2", "password": "testpassword2"})
    token2 = login_response2.json()["access_token"]
    headers2 = {"Authorization": f"Bearer {token2}"}

    response_update = client.put(f"/todos/{todo_id}/items/{item_id}", json={"title": "Updated Item"}, headers=headers2)
    assert response_update.status_code == 404

    check_response = client.get(f"/todos/{todo_id}/items/{item_id}", headers=headers1)
    assert check_response.status_code == 200
    assert check_response.json()["title"] == "Test Item"
    assert check_response.json()["done"] is False

def test_user_cannot_delete_other_users_items(client):
    token1 = create_user_and_get_token(client)
    headers1 = {"Authorization": f"Bearer {token1}"}

    todo_response = client.post("/todos/", json={"title": "Test Todo"}, headers=headers1)
    todo_id = todo_response.json()["id"]

    item_response = client.post(f"/todos/{todo_id}/items/", json={"title": "Test Item"}, headers=headers1)
    item_id = item_response.json()["id"]

    client.post("/signup/", json={"username": "testuser2", "password": "testpassword2"})
    login_response= client.post("/auth/login/", json={"username": "testuser2", "password": "testpassword2"})
    token2 = login_response.json()["access_token"]  
    headers2 = {"Authorization": f"Bearer {token2}"}

    response_delete = client.delete(f"/todos/{todo_id}/items/{item_id}", headers=headers2)
    assert response_delete.status_code == 404

    check_response = client.get(f"/todos/{todo_id}/items/{item_id}", headers=headers1)
    assert check_response.status_code == 200
    assert check_response.json()["title"] == "Test Item"