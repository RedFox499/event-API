import pytest
from fastapi.testclient import TestClient

from models.user_model import User
from models.event_model import Event
from models.registration import Registration

from main import app
from database import TestingSessionLocal, get_db


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture(autouse=True)
def reset_database():
    db = TestingSessionLocal()
    try:
        db.query(Registration).delete()
        db.query(Event).delete()
        db.query(User).delete()
        db.commit()
    finally:
        db.close()