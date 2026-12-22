"""Contact request model and its validation rules."""

import re
from dataclasses import asdict, dataclass

EMAIL_PATTERN = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]{2,}$")
PHONE_PATTERN = re.compile(r"^\+?[0-9 .-]{8,20}$")
MAX_NAME_LENGTH = 60
MAX_EMAIL_LENGTH = 120
MAX_MESSAGE_LENGTH = 1000


@dataclass
class ContactRequest:
    """A message sent by a property owner through the contact form."""

    last_name: str
    first_name: str
    email: str
    phone: str
    message: str

    @classmethod
    def from_form(cls, form: dict[str, str]) -> "ContactRequest":
        """Build a contact request from raw form data, trimming whitespace."""
        return cls(
            last_name=form.get("last_name", "").strip(),
            first_name=form.get("first_name", "").strip(),
            email=form.get("email", "").strip(),
            phone=form.get("phone", "").strip(),
            message=form.get("message", "").strip(),
        )

    def validate(self) -> dict[str, str]:
        """Return one error message per invalid field (empty when valid)."""
        errors: dict[str, str] = {}
        if not 2 <= len(self.last_name) <= MAX_NAME_LENGTH:
            errors["last_name"] = "Indiquez votre nom (2 caractères minimum)."
        if not 2 <= len(self.first_name) <= MAX_NAME_LENGTH:
            errors["first_name"] = "Indiquez votre prénom (2 caractères minimum)."
        if len(self.email) > MAX_EMAIL_LENGTH or not EMAIL_PATTERN.match(self.email):
            errors["email"] = "Indiquez une adresse e-mail valide."
        if self.phone and not PHONE_PATTERN.match(self.phone):
            errors["phone"] = "Indiquez un numéro de téléphone valide."
        if not 10 <= len(self.message) <= MAX_MESSAGE_LENGTH:
            errors["message"] = (
                "Votre message doit contenir entre 10 et 1000 caractères."
            )
        return errors

    def to_dict(self) -> dict[str, str]:
        """Return the request as a plain dictionary (sent to the webhook)."""
        return asdict(self)


def is_valid_email(email: str) -> bool:
    """Tell whether an email address has a valid shape."""
    return len(email) <= MAX_EMAIL_LENGTH and bool(EMAIL_PATTERN.match(email))
