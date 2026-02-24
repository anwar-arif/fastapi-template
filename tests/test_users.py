import pytest
from fastapi import status


def test_create_user(client):
    """Test creating a new user."""
    user_data = {
        "email": "test@example.com",
        "username": "testuser",
        "full_name": "Test User",
        "is_active": True
    }

    response = client.post("/api/v1/users/", json=user_data)
    assert response.status_code == status.HTTP_201_CREATED

    data = response.json()
    assert data["email"] == user_data["email"]
    assert data["username"] == user_data["username"]
    assert data["full_name"] == user_data["full_name"]
    assert "id" in data
    assert "created_at" in data


def test_create_user_duplicate_email(client):
    """Test creating a user with duplicate email."""
    user_data = {
        "email": "test@example.com",
        "username": "testuser1",
        "full_name": "Test User"
    }

    # Create first user
    client.post("/api/v1/users/", json=user_data)

    # Try to create second user with same email
    user_data["username"] = "testuser2"
    response = client.post("/api/v1/users/", json=user_data)

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert "Email already registered" in response.json()["detail"]


def test_create_user_duplicate_username(client):
    """Test creating a user with duplicate username."""
    user_data = {
        "email": "test1@example.com",
        "username": "testuser",
        "full_name": "Test User"
    }

    # Create first user
    client.post("/api/v1/users/", json=user_data)

    # Try to create second user with same username
    user_data["email"] = "test2@example.com"
    response = client.post("/api/v1/users/", json=user_data)

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert "Username already taken" in response.json()["detail"]


def test_read_users(client):
    """Test getting list of users."""
    # Create test users
    users_data = [
        {"email": "user1@example.com", "username": "user1", "full_name": "User One"},
        {"email": "user2@example.com", "username": "user2", "full_name": "User Two"},
    ]

    for user_data in users_data:
        client.post("/api/v1/users/", json=user_data)

    # Get users
    response = client.get("/api/v1/users/")
    assert response.status_code == status.HTTP_200_OK

    data = response.json()
    assert len(data) == 2


def test_read_user(client):
    """Test getting a specific user."""
    user_data = {
        "email": "test@example.com",
        "username": "testuser",
        "full_name": "Test User"
    }

    # Create user
    create_response = client.post("/api/v1/users/", json=user_data)
    user_id = create_response.json()["id"]

    # Get user
    response = client.get(f"/api/v1/users/{user_id}")
    assert response.status_code == status.HTTP_200_OK

    data = response.json()
    assert data["email"] == user_data["email"]
    assert data["username"] == user_data["username"]


def test_read_user_not_found(client):
    """Test getting a non-existent user."""
    response = client.get("/api/v1/users/999")
    assert response.status_code == status.HTTP_404_NOT_FOUND


def test_update_user(client):
    """Test updating a user."""
    user_data = {
        "email": "test@example.com",
        "username": "testuser",
        "full_name": "Test User"
    }

    # Create user
    create_response = client.post("/api/v1/users/", json=user_data)
    user_id = create_response.json()["id"]

    # Update user
    update_data = {"full_name": "Updated Name"}
    response = client.put(f"/api/v1/users/{user_id}", json=update_data)

    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["full_name"] == "Updated Name"
    assert data["email"] == user_data["email"]


def test_update_user_not_found(client):
    """Test updating a non-existent user."""
    update_data = {"full_name": "Updated Name"}
    response = client.put("/api/v1/users/999", json=update_data)
    assert response.status_code == status.HTTP_404_NOT_FOUND


def test_delete_user(client):
    """Test deleting a user."""
    user_data = {
        "email": "test@example.com",
        "username": "testuser",
        "full_name": "Test User"
    }

    # Create user
    create_response = client.post("/api/v1/users/", json=user_data)
    user_id = create_response.json()["id"]

    # Delete user
    response = client.delete(f"/api/v1/users/{user_id}")
    assert response.status_code == status.HTTP_200_OK

    # Verify user is deleted
    get_response = client.get(f"/api/v1/users/{user_id}")
    assert get_response.status_code == status.HTTP_404_NOT_FOUND


def test_delete_user_not_found(client):
    """Test deleting a non-existent user."""
    response = client.delete("/api/v1/users/999")
    assert response.status_code == status.HTTP_404_NOT_FOUND


def test_health_check(client):
    """Test health check endpoint."""
    response = client.get("/health")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"status": "healthy"}


def test_root_endpoint(client):
    """Test root endpoint."""
    response = client.get("/")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "message" in data
    assert "version" in data
