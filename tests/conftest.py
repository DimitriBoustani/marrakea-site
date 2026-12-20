"""Shared fixtures for the test suite."""

import re

import pytest
from flask import Flask
from flask.testing import FlaskClient

from app import create_app


@pytest.fixture
def app() -> Flask:
    """Create an application configured for testing."""
    return create_app({"TESTING": True, "SECRET_KEY": "test-secret-key"})


@pytest.fixture
def client(app: Flask) -> FlaskClient:
    """Return a test client that keeps cookies between requests."""
    return app.test_client()


@pytest.fixture
def csrf_token(client: FlaskClient) -> str:
    """Load the home page and return the CSRF token placed in its forms."""
    page = client.get("/").get_data(as_text=True)
    match = re.search(r'name="csrf_token" value="([^"]+)"', page)
    assert match is not None
    return match.group(1)


@pytest.fixture
def valid_contact_form(csrf_token: str) -> dict[str, str]:
    """Return a contact form that passes every validation rule."""
    return {
        "csrf_token": csrf_token,
        "last_name": "Martin",
        "first_name": "Julien",
        "email": "julien@example.com",
        "phone": "+33 6 12 34 56 78",
        "message": "Bonjour, j'ai un appartement à Guéliz.",
    }
