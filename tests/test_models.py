"""Unit tests of the models (no HTTP request involved)."""

import pytest

from app.models.contact import ContactRequest, is_valid_email
from app.models.content import get_faq, get_offers, get_stats
from app.models.visit_counter import VisitCounter
from app.models.webhook import send_to_webhook


def make_request(**overrides: str) -> ContactRequest:
    """Build a valid contact request, optionally replacing some fields."""
    fields = {
        "last_name": "Martin",
        "first_name": "Julien",
        "email": "julien@example.com",
        "phone": "",
        "message": "Bonjour, je souhaite un rendez-vous.",
    }
    fields.update(overrides)
    return ContactRequest.from_form(fields)


def test_valid_request_has_no_error() -> None:
    assert make_request().validate() == {}


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("last_name", ""),
        ("last_name", "M"),
        ("first_name", " "),
        ("email", "julien@"),
        ("email", "julien.example.com"),
        ("email", "a b@example.com"),
        ("phone", "abc"),
        ("phone", "123"),
        ("message", "Court"),
        ("message", "x" * 1001),
    ],
)
def test_invalid_field_is_reported(field: str, value: str) -> None:
    errors = make_request(**{field: value}).validate()
    assert list(errors) == [field]


def test_phone_is_optional() -> None:
    assert "phone" not in make_request(phone="").validate()


def test_form_values_are_trimmed() -> None:
    contact_request = make_request(last_name="  Martin  ")
    assert contact_request.last_name == "Martin"


@pytest.mark.parametrize(
    ("email", "expected"),
    [("a@b.fr", True), ("a@b", False), ("", False), ("a" * 120 + "@b.fr", False)],
)
def test_is_valid_email(email: str, expected: bool) -> None:
    assert is_valid_email(email) is expected


def test_visit_counter_increments() -> None:
    counter = VisitCounter()
    assert counter.increment() == 1
    assert counter.increment() == 2
    assert counter.count == 2


def test_webhook_is_skipped_without_https_url() -> None:
    assert send_to_webhook("", {"email": "a@b.fr"}) is False
    assert send_to_webhook("http://insecure.example", {"email": "a@b.fr"}) is False


def test_content_is_complete() -> None:
    assert len(get_stats()) == 4
    assert len(get_faq()) == 8
    assert [len(offer.features) for offer in get_offers()] == [5, 5]
