import pytest
from app import create_app
from app.models import get_connection

@pytest.fixture
def client(tmp_path):
    database = str(tmp_path / "test_students.db")
    app = create_app({"TESTING": True, "DATABASE": database})
    with app.test_client() as client:
        yield client

def add_sample(client):
    return client.post("/add", data={
        "name": "Ali Khan", "email": "ali@example.com", "course": "Software Engineering"
    }, follow_redirects=True)

def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Student Management System" in response.data

def test_add_student(client):
    response = add_sample(client)
    assert response.status_code == 200
    assert b"Ali Khan" in response.data

def test_update_and_delete_student(client):
    add_sample(client)
    response = client.post("/update/1", data={
        "name": "Ali Updated", "email": "ali2@example.com", "course": "DevOps"
    }, follow_redirects=True)
    assert b"Ali Updated" in response.data
    response = client.post("/delete/1", follow_redirects=True)
    assert b"Ali Updated" not in response.data
