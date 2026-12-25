def test_signup(client):
    response = client.post(
        "/signup",
        json={"username": "testuser", "password": "testpassword"}
    )
    assert response.status_code == 201
    assert response.json() ["username"] == "testuser"

def test_signup_duplicate_username(client):
    client.post(
        "/signup",
        json={"username": "testuser", "password": "testpassword"}
    )
    response = client.post(
        "/signup",
        json={"username": "testuser", "password": "testpassword"}
    )
    assert response.status_code == 409

def test_login(client):
    client.post(
        "/signup",
        json={"username": "testuser", "password": "testpassword"}
    )
    response = client.post(
        "/auth/login",
        json={"username": "testuser", "password": "testpassword"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

def test_login_wrong_password(client):
    client.post(
        "/signup",
        json={"username": "testuser", "password": "testpassword"}
    )
    response = client.post(
        "/auth/login",
        json={"username": "testuser", "password": "wrongpassword"}
    )
    assert response.status_code == 401

def test_logout(client):
    client.post("/signup",json={"username":"testuser","password":"password123"})
    
    login_response = client.post("/auth/login",json={"username":"testuser","password":"password123"})
    token=login_response.json()["access_token"]
    headers = { "Authorization":f"Bearer {token}"}

    logout_response = client.post("/auth/logout",headers=headers)
    assert logout_response.status_code == 200

    todos_response = client.get("/todos/",headers=headers)

    assert todos_response.status_code == 401
