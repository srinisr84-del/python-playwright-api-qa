# Author: Srinivasa Raja (Independent Individual — India)
# Created: 2026-12-26 | Status: Clean-Room Fresh Build (Personal Fedora Laptop)
# IP Declaration: Zero prior-employer code, client data, or proprietary assets used.
# License: MIT

import os
from typing import Iterator

import pytest
import requests

BASE_URL = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com").rstrip("/")
TIMEOUT_SEC = 15
REQUIRED_POST_KEYS = {"userId", "id", "title", "body"}


@pytest.fixture(scope="module")
def http() -> Iterator[requests.Session]:
    with requests.Session() as session:
        session.headers.update({"Accept": "application/json"})
        yield session


@pytest.mark.api
def test_list_posts_returns_valid_schema(http: requests.Session) -> None:
    resp = http.get(f"{BASE_URL}/posts", timeout=TIMEOUT_SEC)
    assert resp.status_code == 200
    payload = resp.json()
    assert isinstance(payload, list) and len(payload) > 0
    assert REQUIRED_POST_KEYS.issubset(payload[0].keys())


@pytest.mark.api
def test_get_single_post(http: requests.Session) -> None:
    resp = http.get(f"{BASE_URL}/posts/1", timeout=TIMEOUT_SEC)
    assert resp.status_code == 200
    data = resp.json()
    assert data["id"] == 1
    assert isinstance(data["title"], str) and data["title"].strip() != ""


@pytest.mark.api
def test_get_nonexistent_post_returns_404(http: requests.Session) -> None:
    resp = http.get(f"{BASE_URL}/posts/999999", timeout=TIMEOUT_SEC)
    assert resp.status_code == 404


@pytest.mark.api
def test_create_post_echoes_payload(http: requests.Session) -> None:
    new_post = {"title": "QA smoke title", "body": "Automated check", "userId": 1}
    resp = http.post(f"{BASE_URL}/posts", json=new_post, timeout=TIMEOUT_SEC)
    assert resp.status_code == 201
    created = resp.json()
    assert created["title"] == new_post["title"]
    assert "id" in created


@pytest.mark.api
def test_response_time_within_budget(http: requests.Session) -> None:
    resp = http.get(f"{BASE_URL}/posts/1", timeout=TIMEOUT_SEC)
    assert resp.status_code == 200
    assert resp.elapsed.total_seconds() < 5.0
