
def test_get_user_by_id_pass(client):
    response = client.post(
        "/users",
        json={"name": "test",
              "email": "test@example.com"}
    )
    response_get = client.get(
        f"/users/{response.json()['id']}"
    )
    assert response_get.status_code == 200
    assert response_get.json()["name"] == "test"
    assert response_get.json()["email"] == "test@example.com"

def test_delete_user_by_id_pass(client):
    response = client.post(
        "/users",
        json={"name": "test",
              "email": "test1337@example.com"}
    )
    response_delete = client.delete(
        f"/users/{response.json()['id']}"
    )
    assert response_delete.status_code == 200
    assert response_delete.json()["name"] == "test"
    assert response_delete.json()["email"] == "test1337@example.com"

    response_get = client.get(f"/users/{response.json()['id']}")
    assert response_get.status_code == 404

def test_delete_user_by_id_fail(client):
    response_delete = client.delete(
        f"/users/{1999}"
    )
    assert response_delete.status_code == 404

def test_get_user_by_id_fail(client):
    response_get = client.get(
        f"/users/{19999}"
    )
    assert response_get.status_code == 404


def test_create_user(client):
    response = client.post(
        "/users",
        json={"name": "test",
        "email": "test@example.com"}
    )
    assert response.status_code == 200
    assert response.json()["name"] == "test"
    assert response.json()["email"] == "test@example.com"


def test_duplicate_user(client):
    response = client.post(
        "/users",
        json={"name": "test",
        "email": "duplicate@example.com"}
    )
    response = client.post(
        "/users",
        json={"name": "test",
              "email": "duplicate@example.com"}
    )
    assert response.status_code == 409
    assert response.json()["detail"] == "Email already registered"

def test_update_user_pass(client):
    create_user = client.post(
        "/users",
        json={"name": "test",
              "email": "test@example.com"}
    )
    assert create_user.status_code == 200
    assert create_user.json()["name"] == "test"
    assert create_user.json()["email"] == "test@example.com"

    user_id = create_user.json()["id"]
    update_user = client.put(f"/users/{user_id}", json={
        "name": "new_name",
        "email": "new@example.com"
    })
    assert update_user.status_code == 200
    assert update_user.json()["name"] == "new_name"
    assert update_user.json()["email"] == "new@example.com"


def test_update_user_fail(client):
    update_user = client.put(f"/users/{1337}", json={
        "name": "new_name",
        "email": "new@example.com"
    })
    assert update_user.status_code == 404
    assert update_user.json()["detail"] == "User not found"

def test_update_user_same_email_fail(client):
    create_user1 = client.post(
        "/users",
        json={"name": "test1",
              "email": "test1@example.com"}
    )
    assert create_user1.status_code == 200
    create_user2 = client.post(
            "/users",
            json={"name": "test2",
                  "email": "test2@example.com"}
        )
    assert create_user2.status_code == 200
    user_id = create_user1.json()["id"]
    update_user1 = client.put(f"/users/{user_id}", json={
        "name": "test1",
        "email": "test2@example.com"
    })
    assert update_user1.status_code == 409
    assert update_user1.json()["detail"] == "Email already registered"

    response_get = client.get(
        f"/users/{user_id}"
    )
    assert response_get.status_code == 200
    assert response_get.json()["email"] == "test1@example.com"

def test_delete_user_cascade_registration(client):
    # Создаём пользователя
    user = client.post("/users", json={
        "name": "Test User",
        "email": "cascade@example.com"
    })
    assert user.status_code == 200
    user_id = user.json()["id"]

    # Создаём событие
    event = client.post("/events", json={
        "title": "Test Event",
        "description": "Test description",
        "location": "Almaty",
        "capacity": 10,
        "start": "2026-11-14T18:00:00",
        "end": "2026-11-15T18:00:00"
    })
    assert event.status_code == 200
    event_id = event.json()["id"]

    # Регистрируем пользователя
    registration = client.post("/registrations", json={
        "event_id": event_id,
        "user_id": user_id
    })
    assert registration.status_code == 200

    # Удаляем пользователя
    delete_response = client.delete(f"/users/{user_id}")
    assert delete_response.status_code == 200

    # Проверяем, что пользователь удалён
    get_user = client.get(f"/users/{user_id}")
    assert get_user.status_code == 404

    # Проверяем, что регистрация тоже удалена
    get_registrations = client.get("/registrations")
    assert get_registrations.status_code == 200

    remaining_ids = [
        item["id"] for item in get_registrations.json()
    ]
    assert registration.json()["id"] not in remaining_ids

def test_duplicate_user_email(client):
    first = client.post("/users", json={
        "name": "First User",
        "email": "same@example.com"
    })
    assert first.status_code == 200

    second = client.post("/users", json={
        "name": "Second User",
        "email": "same@example.com"
    })

    assert second.status_code == 409
    assert second.json()["detail"] == "Email already registered"
