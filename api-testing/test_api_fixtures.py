
import httpx
import datetime
import pytest
import logging
import time

@pytest.fixture
def payload():
    return {
        "name": "Login test",
        "status": "failed",
        "priority": 1,
    }

def test_verify_name_status(payload):

    assert payload["name"] == "Login test"
    assert payload["status"] == "failed"

def test_verify_prio_name(payload):

    assert payload["priority"] == 1
    assert payload["name"] != ""

@pytest.fixture
def client():
    client = httpx.Client(timeout = 5)

    yield client 

    client.close()

def test_get_request_client(client):
    response = client.get("https://httpbin.org/get")

    assert response.status_code == 200

def test_get_request_fail_client(client):
    response = client.get("https://httpbin.org/status/404")

    assert response.status_code == 404