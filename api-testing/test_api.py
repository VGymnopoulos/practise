import httpx
import datetime
import pytest
import logging
import time

logging.basicConfig(level=logging.INFO)

# def test_get_request():

#     response = httpx.get("https://httpbin.org/get")
    
#     data = response.json()

#     assert response.status_code == 200
#     assert "url" in data
#     assert data["url"] ==  "https://httpbin.org/get"
#     assert data["args"] == {}
#     assert response.headers["content-type"] == "application/json"
#     assert "origin" in response.text
#     assert response.elapsed < datetime.timedelta(seconds = 3)


# def test_get_not_found():
    
#     response = httpx.get("https://httpbin.org/status/404")

#     assert response.status_code == 404


# def test_get_with_query_params():
#     response = httpx.get("https://httpbin.org/get?status=failed&limit=10")

#     data = response.json()

#     assert response.status_code == 200
#     assert data["args"]["status"] == "failed"
#     assert data["args"]["limit"] == "10" 

# def test_post_login():

#     payload = {
#     "name": "Login test",
#     "status": "failed",
#     "priority": 1,
# }
#     response = httpx.post("https://httpbin.org/post", json = payload)

#     data =response.json()

#     assert response.status_code == 200
#     assert data["json"] == payload
#     assert "json" in response.headers["content-type"] 
 
# #response.status_code
# # response.headers
# # response.text
# # response.json()
# # response.elapsed

# def test_timeout():

#     with pytest.raises(httpx.TimeoutException) as exec_info:
#         reponse = httpx.get(
#             "https://httpbin.org/delay/5", 
#         timeout = 2)
    
#     assert isinstance(exec_info.value, httpx.TimeoutException)
#     assert str(exec_info.value) != ""


# def test_invalid_port():

#     with pytest.raises(httpx.ConnectError) as exec_info:
#         httpx.get(
#                 "http://127.0.0.1:9999"
#         )


# def test_server_error_exception():

#     with pytest.raises(httpx.HTTPStatusError) as exec_info:
#         response = httpx.get("https://httpbin.org/status/500")
#         response.raise_for_status()

    
#     assert exec_info.value.response.status_code == 500



def make_request(method, url, **kwargs):

    logging.info(f"Sending {method} request to {url}")
    start = time.perf_counter()

    try:

        response = httpx.request(
        method,
        url,
        **kwargs,
        )

        logging.info(f"Response received: {response.status_code}")
        return response

    except httpx.TimeoutException as timeout_exec_info:
        logging.error(timeout_exec_info)
        raise

    except httpx.RequestError as request_exec_info:
        logging.error(request_exec_info)
        raise

    finally:
        elapsed = time.perf_counter() - start
        logging.info(f"Duration {elapsed:.2f}")

    


def test_get_make_request():

    params = {
    "status": "failed",
    "limit": 10,
}

    headers = {
    "X-Test-Environment": "qa",
    "X-Test-Run-ID": "12345",
}

    response = make_request("GET", "https://httpbin.org/get", 
    params = params, 
    headers = headers)
    data = response.json()

    assert response.status_code == 200
    assert data["args"]["status"] == "failed"
    assert data["args"]["limit"] == "10"
    assert data["headers"]["X-Test-Environment"] == "qa"
    assert data["headers"]["X-Test-Run-Id"] == "12345"

def test_post_make_request():

    payload = {
    "test": "agentic-qa",
    "version": 1,
}

    response = make_request("POST", "https://httpbin.org/post", json = payload)
    data = response.json()

    assert response.status_code == 200
    assert data["json"] == payload

def test_timeout():

    with pytest.raises(httpx.TimeoutException) as exec_info:
        reponse = make_request("GET",
                url = "https://httpbin.org/delay/5", 
                timeout = 2
                )

    logging.warning(exec_info)
    assert isinstance(exec_info.value, httpx.TimeoutException)
    assert str(exec_info.value) != ""

