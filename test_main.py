from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_root():
    """
    Test that the root endpoint redirects to /docs.
    """
    response = client.get("/")
    assert response.status_code == 200 or response.status_code == 307 or response.status_code == 301

def test_countries():
    """
    Test that the /countries endpoint returns the expected list of countries.
    """
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]

def test_spain_cities():
    """
    Test that the /countries/Spain endpoint returns the expected cities in Spain.
    """
    response = client.get("/countries/Spain")
    assert response.status_code == 200
    assert sorted(response.json()) == ["Seville"]

def test_spain_seville_january():
    """
    Test the /countries/Spain/Seville/January endpoint for correct weather data.
    """
    response = client.get("/countries/Spain/Seville/January")
    assert response.status_code == 200
    data = response.json()
    assert "high" in data and "low" in data