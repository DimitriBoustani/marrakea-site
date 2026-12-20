"""Security checks: HTTP headers, scripts and consent."""

import re

from flask.testing import FlaskClient


def test_security_headers_are_sent(client: FlaskClient) -> None:
    headers = client.get("/").headers
    assert "default-src 'self'" in headers["Content-Security-Policy"]
    assert headers["X-Content-Type-Options"] == "nosniff"
    assert headers["X-Frame-Options"] == "DENY"


def test_page_has_no_inline_script(client: FlaskClient) -> None:
    page = client.get("/").get_data(as_text=True)
    inline_scripts = re.findall(r"<script(?![^>]*\bsrc=)[^>]*>", page)
    assert inline_scripts == []


def test_page_loads_no_third_party_resource(client: FlaskClient) -> None:
    page = client.get("/").get_data(as_text=True)
    resource_urls = re.findall(r'<(?:script|link|img)[^>]+(?:src|href)="([^"]+)"', page)
    assert resource_urls
    assert all(url.startswith("/static/") for url in resource_urls)


def test_analytics_is_not_loaded_before_consent(client: FlaskClient) -> None:
    page = client.get("/").get_data(as_text=True)
    assert '<script src="/static/js/analytics.js"' not in page
    assert 'id="cookie-banner"' in page


def test_session_cookie_is_protected(client: FlaskClient) -> None:
    cookie = client.get("/").headers["Set-Cookie"]
    assert "HttpOnly" in cookie
    assert "SameSite=Lax" in cookie
