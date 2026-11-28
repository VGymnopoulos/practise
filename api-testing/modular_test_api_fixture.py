import httpx
import pytest
import logging
import time

@pytest.fixture
def test_data():
    return {
    "name": "Agentic QA",
    "status": "passed"
}   

@pytest.fixture
def base_url():
    return "https://httpbin.org"

@pytest.fixture
def create_client(base_url):
    with httpx.Client(base_url = base_url, timeout = 5) as client:
        yield client

def test_get_request(test_data, create_client):

    response = create_client.get("/get")
    assert response.status_code == 200

def test_not_found(test_data, create_client):
    response = create_client.get("/status/404")
    assert response.status_code == 404


def test_payload(test_data):
    assert test_data["name"] == "Agentic QA"
    assert test_data["status"] == "passed"

@pytest.mark.parametrize(
    "endpoint,expected_status",
    [
       ("/get", 200),
       ("status/404", 404),
       ("status/500", 500),
       ("/status/201", 201)

    ],
    ids = [
        "succesful_get",
        "not_found",
        "server_error",
        "created"
    ]
)
def test_api_endpoints(create_client, endpoint, expected_status):

    response = create_client.get(url = endpoint)

    assert response.status_code == expected_status
