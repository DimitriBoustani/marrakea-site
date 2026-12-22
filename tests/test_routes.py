"""Functional tests: each test sends real HTTP requests to the application."""

from flask.testing import FlaskClient

from models.visit_counter import visit_counter


def test_home_page_is_displayed(client: FlaskClient) -> None:
    response = client.get("/")
    page = response.get_data(as_text=True)
    assert response.status_code == 200
    assert "Confiez" in page
    assert page.count('class="accordion__button"') == 8
    assert page.count('class="feature"') == 10


def test_valid_contact_is_accepted(
    client: FlaskClient, valid_contact_form: dict[str, str]
) -> None:
    response = client.post("/contact", data=valid_contact_form)
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/#contact")
    # The confirmation is displayed once, after the redirection
    page = client.get("/").get_data(as_text=True)
    assert "votre demande a bien été envoyée" in page


def test_invalid_contact_shows_errors_and_keeps_values(
    client: FlaskClient, valid_contact_form: dict[str, str]
) -> None:
    valid_contact_form["email"] = "julien@"
    response = client.post("/contact", data=valid_contact_form)
    page = response.get_data(as_text=True)
    assert response.status_code == 422
    assert "Indiquez une adresse e-mail valide." in page
    assert 'value="Martin"' in page


def test_contact_without_csrf_token_is_rejected(
    client: FlaskClient, valid_contact_form: dict[str, str]
) -> None:
    del valid_contact_form["csrf_token"]
    assert client.post("/contact", data=valid_contact_form).status_code == 400


def test_submitted_html_is_escaped(
    client: FlaskClient, valid_contact_form: dict[str, str]
) -> None:
    valid_contact_form["last_name"] = "<script>alert(1)</script>"
    valid_contact_form["email"] = "invalid"
    page = client.post("/contact", data=valid_contact_form).get_data(as_text=True)
    assert "<script>alert(1)</script>" not in page
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in page


def test_newsletter_requires_consent(client: FlaskClient, csrf_token: str) -> None:
    form = {"csrf_token": csrf_token, "email": "julien@example.com"}
    client.post("/newsletter", data=form)
    assert "Cochez la case" in client.get("/").get_data(as_text=True)


def test_newsletter_with_consent_is_accepted(
    client: FlaskClient, csrf_token: str
) -> None:
    form = {"csrf_token": csrf_token, "email": "julien@example.com", "consent": "on"}
    client.post("/newsletter", data=form)
    assert "inscription est enregistrée" in client.get("/").get_data(as_text=True)


def test_visit_endpoint_counts_one_view(client: FlaskClient) -> None:
    before = visit_counter.count
    assert client.post("/api/visit").status_code == 204
    assert visit_counter.count == before + 1


def test_unknown_page_returns_custom_404(client: FlaskClient) -> None:
    response = client.get("/unknown-page")
    assert response.status_code == 404
    assert "Cette page n’existe pas" in response.get_data(as_text=True)


def test_legal_page_is_displayed(client: FlaskClient) -> None:
    response = client.get("/mentions-legales/")
    assert response.status_code == 200
    assert "Données personnelles" in response.get_data(as_text=True)


def test_home_page_links_to_legal_page(client: FlaskClient) -> None:
    assert "/mentions-legales/" in client.get("/").get_data(as_text=True)
