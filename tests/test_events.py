def test_create_event(client):
    response = client.post('/events', json={
        "title": "event1",
        "description": "description",
        "location": "loc",
        "capacity": 1,
        "start": "2026-11-14T18:00:00",
        "end": "2026-11-15T18:00:00",
    })
    assert response.status_code == 200
    assert response.json()["capacity"] == 1
    assert response.json()["id"] is not None
    assert response.json()['title'] == "event1"
    assert response.json()['description'] == "description"
    assert response.json()['location'] == "loc"
    assert response.json()['start'] == "2026-11-14T18:00:00"
    assert response.json()['end'] == "2026-11-15T18:00:00"

def test_create_event_capacity_zero(client):
    response = client.post('/events', json={
        "title": "event1",
        "description": "description",
        "location": "loc",
        "capacity": 0,
        "start": "2026-11-14T18:00:00",
        "end": "2026-11-15T18:00:00",
    })
    assert response.status_code == 422

def test_get_event_by_id_pass(client):
    create_event = client.post('/events', json={
        "title": "event1",
        "description": "description",
        "location": "loc",
        "capacity": 1,
        "start": "2026-11-14T18:00:00",
        "end": "2026-11-15T18:00:00",
    })
    assert create_event.status_code == 200
    event_id = create_event.json()["id"]

    get_event = client.get(f'/events/{event_id}')

    assert get_event.status_code == 200
    assert get_event.json()["title"] == "event1"

def test_get_event_by_id_fail(client):
    get_event = client.get(f'/events/{1337}')
    assert get_event.status_code == 404

def test_delete_event_pass(client):
    create_event = client.post('/events', json={
        "title": "event1",
        "description": "description",
        "location": "loc",
        "capacity": 1,
        "start": "2026-11-14T18:00:00",
        "end": "2026-11-15T18:00:00",
    })
    assert create_event.status_code == 200

    event_id = create_event.json()["id"]
    delete_event = client.delete(f'/events/{event_id}')

    assert delete_event.status_code == 200
    assert delete_event.json()["title"] == "event1"

    get_event = client.get(f'/events/{event_id}')
    assert get_event.status_code == 404

def test_delete_event_fail(client):
    delete_event = client.delete(f'/events/{1333}')
    assert delete_event.status_code == 404

def test_update_event_pass(client):
    create_event = client.post('/events', json={
        "title": "event1",
        "description": "description",
        "location": "loc",
        "capacity": 1,
        "start": "2026-11-14T18:00:00",
        "end": "2026-11-15T18:00:00",
    })
    assert create_event.status_code == 200
    event_id = create_event.json()["id"]

    update_event = client.patch(f'/events/{event_id}', json={
        "title": "event_new",
    })
    assert update_event.status_code == 200
    assert update_event.json()["title"] == "event_new"
    assert update_event.json()["description"] == "description"
    assert update_event.json()["location"] == "loc"
    assert update_event.json()["capacity"] == 1
    assert update_event.json()["start"] == "2026-11-14T18:00:00"
    assert update_event.json()["end"] == "2026-11-15T18:00:00"

def test_update_event_fail(client):
    update_event = client.patch(f'/events/{1335}', json={
        "title": "event_new",
    })
    assert update_event.status_code == 404

def test_update_event_capacity_fail(client):
    create_event = client.post('/events', json={
        "title": "event1",
        "description": "description",
        "location": "loc",
        "capacity": 2,
        "start": "2026-11-14T18:00:00",
        "end": "2026-11-15T18:00:00",
    })
    assert create_event.status_code == 200
    event_id = create_event.json()["id"]

    create_user = client.post(
        "/users",
        json={"name": "test",
              "email": "test@example.com"}
    )
    assert create_user.status_code == 200
    create_user2 = client.post(
        "/users",
        json={"name": "test",
              "email": "test1@example.com"}
    )
    assert create_user2.status_code == 200
    create_registration1 = client.post(
        "/registrations",
        json={
            "event_id": event_id,
            "user_id": create_user.json()["id"],
        }
    )
    assert create_registration1.status_code == 200
    create_registration2 = client.post(
        "/registrations",
        json={
            "event_id": event_id,
            "user_id": create_user2.json()["id"],
        }
    )
    assert create_registration2.status_code == 200

    update_event = client.patch(f'/events/{event_id}', json={
        "capacity": 1,
    })
    assert update_event.status_code == 409

def test_update_event_capacity_pass(client):
    create_event = client.post('/events', json={
        "title": "event1",
        "description": "description",
        "location": "loc",
        "capacity": 3,
        "start": "2026-11-14T18:00:00",
        "end": "2026-11-15T18:00:00",
    })
    assert create_event.status_code == 200
    event_id = create_event.json()["id"]

    create_user = client.post(
        "/users",
        json={"name": "test",
              "email": "test@example.com"}
    )
    assert create_user.status_code == 200
    create_user2 = client.post(
        "/users",
        json={"name": "test",
              "email": "test1@example.com"}
    )
    assert create_user2.status_code == 200
    create_registration1 = client.post(
        "/registrations",
        json={
            "event_id": event_id,
            "user_id": create_user.json()["id"],
        }
    )
    assert create_registration1.status_code == 200
    create_registration2 = client.post(
        "/registrations",
        json={
            "event_id": event_id,
            "user_id": create_user2.json()["id"],
        }
    )
    assert create_registration2.status_code == 200

    update_event = client.patch(f'/events/{event_id}', json={
        "capacity": 2,
    })
    assert update_event.status_code == 200
    assert update_event.json()["capacity"] == 2

def test_update_event_date_fail(client):
    create_event = client.post('/events', json={
        "title": "event1",
        "description": "description",
        "location": "loc",
        "capacity": 1,
        "start": "2026-11-14T18:00:00",
        "end": "2026-11-15T18:00:00",
    })
    assert create_event.status_code == 200
    event_id = create_event.json()["id"]

    update_event = client.patch(f'/events/{event_id}', json={
        "end": "2026-11-13T18:00:00",
    })

    assert update_event.status_code == 422
    assert update_event.json()['detail'] == "end time cannot be before start time"

def test_query_pass(client):
    create_event = client.post('/events', json={
        "title": "event1",
        "description": "description",
        "location": "Almaty",
        "capacity": 1,
        "start": "2026-11-14T18:00:00",
        "end": "2026-11-15T18:00:00",
    })
    assert create_event.status_code == 200

    create_event2 = client.post('/events', json={
        "title": "event2",
        "description": "description",
        "location": "Astana",
        "capacity": 1,
        "start": "2026-11-14T18:00:00",
        "end": "2026-11-15T18:00:00",
    })
    assert create_event.status_code == 200

    get_event = client.get(f'/events?location=Almaty')

    assert get_event.status_code == 200
    assert len(get_event.json()) == 1
    assert get_event.json()[0]["location"] == "Almaty"

    get_event2 = client.get(f'/events?location=Astana')

    assert get_event2.status_code == 200
    assert len(get_event2.json()) == 1
    print(get_event2.json())
    assert get_event2.json()[0]["location"] == "Astana"

    get_event3 = client.get(f'/events?location=London')
    assert get_event3.status_code == 200
    assert get_event3.json() == []


def create_test_event(client, title, location):
    response = client.post("/events", json={
        "title": title,
        "description": "Test description",
        "location": location,
        "capacity": 10,
        "start": "2026-11-14T18:00:00",
        "end": "2026-11-15T18:00:00",
    })
    assert response.status_code == 200
    return response.json()


def test_events_pagination_limit(client):
    for i in range(3):
        create_test_event(client, f"event{i}", "Almaty")

    response = client.get("/events", params={
        "page": 1,
        "limit": 2,
    })

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_events_pagination_offset(client):
    for i in range(3):
        create_test_event(client, f"event{i}", "Almaty")

    page1 = client.get("/events", params={
        "page": 1,
        "limit": 2,
    })

    page2 = client.get("/events", params={
        "page": 2,
        "limit": 2,
    })

    assert page1.status_code == 200
    assert page2.status_code == 200

    ids_page1 = {event["id"] for event in page1.json()}
    ids_page2 = {event["id"] for event in page2.json()}

    assert len(page2.json()) == 1
    assert ids_page1.isdisjoint(ids_page2)


def test_events_filter_with_pagination(client):
    create_test_event(client, "event1", "Almaty")
    create_test_event(client, "event2", "Almaty")
    create_test_event(client, "event3", "Astana")

    response = client.get("/events", params={
        "location": "Almaty",
        "page": 1,
        "limit": 1,
    })

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["location"] == "Almaty"

def test_delete_event_cascade_registration(client):
    user = client.post("/users", json={
        "name": "Test User",
        "email": "event_cascade@example.com"
    })
    assert user.status_code == 200
    user_id = user.json()["id"]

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

    registration = client.post("/registrations", json={
        "event_id": event_id,
        "user_id": user_id
    })
    assert registration.status_code == 200

    delete_response = client.delete(f"/events/{event_id}")
    assert delete_response.status_code == 200

    get_event = client.get(f"/events/{event_id}")
    assert get_event.status_code == 404

    get_user = client.get(f"/users/{user_id}")
    assert get_user.status_code == 200

    get_registrations = client.get("/registrations")
    assert get_registrations.status_code == 200
    assert registration.json()["id"] not in [
        item["id"] for item in get_registrations.json()
    ]