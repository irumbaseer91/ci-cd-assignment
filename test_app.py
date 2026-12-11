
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

    assert response.status_code == 200
    assert b"Calculation result" in response.data
    assert b"8.0" in response.data
    
def test_division_by_zero():
    client = app.test_client()

    response = client.post("/", data={
        "a": "5",
        "b": "0",
        "operation": "divide"
    })

    assert b"Invalid input or division by zero" in response.data


def test_square():
    client = app.test_client()

    response = client.post("/", data={
        "a": "5",
        "operation": "square"
    })

    assert b"25.0" in response.data


def test_square_root():
    client = app.test_client()

    response = client.post("/", data={
        "a": "25",
        "operation": "square_root"
    })

    assert b"5.0" in response.data
