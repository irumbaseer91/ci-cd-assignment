
from app import app


def test_home_page():
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b"Python Calculator" in response.data


def test_addition():
    client = app.test_client()

    response = client.post("/", data={
        "a": "5",
        "b": "3",
        "operation": "add"
    })

    assert b"Result: 8.0" in response.data


def test_division_by_zero():
    client = app.test_client()

    response = client.post("/", data={
        "a": "5",
        "b": "0",
        "operation": "divide"
    })

    assert b"Invalid input or division by zero" in response.data
