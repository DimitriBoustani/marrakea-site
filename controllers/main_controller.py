"""Routes of the website."""

import secrets

from flask import (
    Blueprint,
    Response,
    abort,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from werkzeug.wrappers import Response as WerkzeugResponse

from models.contact import ContactRequest, is_valid_email
from models.content import get_faq, get_offers, get_stats
from models.visit_counter import visit_counter
from models.webhook import send_to_webhook

main_blueprint = Blueprint("main", __name__)


def get_csrf_token() -> str:
    """Return the CSRF token of the session, creating it on first use."""
    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_urlsafe(32)
    return session["csrf_token"]


def check_csrf_token() -> None:
    """Reject the request when the form token does not match the session."""
    expected_token = session.get("csrf_token", "")
    received_token = request.form.get("csrf_token", "")
    if not expected_token or not secrets.compare_digest(expected_token, received_token):
        abort(400)


def render_home(
    contact_errors: dict[str, str] | None = None,
    contact_values: dict[str, str] | None = None,
    status_code: int = 200,
) -> tuple[str, int]:
    """Render the home page with the content provided by the models."""
    page = render_template(
        "index.html",
        stats=get_stats(),
        offers=get_offers(),
        faq_items=get_faq(),
        contact_errors=contact_errors or {},
        contact_values=contact_values or {},
        csrf_token=get_csrf_token(),
        tally_form_url=current_app.config["TALLY_FORM_URL"],
        static_export=current_app.config["STATIC_EXPORT"],
    )
    return page, status_code


@main_blueprint.get("/")
def home() -> tuple[str, int]:
    """Display the home page."""
    return render_home()


@main_blueprint.post("/contact")
def submit_contact() -> tuple[str, int] | WerkzeugResponse:
    """Validate the contact form on the server, then confirm or show errors."""
    check_csrf_token()
    contact_request = ContactRequest.from_form(request.form)
    errors = contact_request.validate()
    if errors:
        return render_home(errors, contact_request.to_dict(), status_code=422)

    send_to_webhook(current_app.config["MAKE_WEBHOOK_URL"], contact_request.to_dict())
    flash("Merci, votre demande a bien été envoyée.", "contact")
    # Post/Redirect/Get: reloading the page does not send the form twice.
    return redirect(url_for("main.home") + "#contact")


@main_blueprint.post("/newsletter")
def subscribe_newsletter() -> WerkzeugResponse:
    """Register a newsletter subscription when the consent box is ticked."""
    check_csrf_token()
    email = request.form.get("email", "").strip()
    has_consent = request.form.get("consent") == "on"
    if not is_valid_email(email):
        flash("Indiquez une adresse e-mail valide.", "newsletter")
    elif not has_consent:
        flash("Cochez la case pour confirmer votre inscription.", "newsletter")
    else:
        flash("Votre inscription est enregistrée.", "newsletter")
    return redirect(url_for("main.home") + "#newsletter")


@main_blueprint.post("/api/visit")
def record_visit() -> Response:
    """Count one anonymous page view (called only after cookie consent)."""
    visit_counter.increment()
    return Response(status=204)


@main_blueprint.get("/mentions-legales/")
def legal_notice() -> str:
    """Display the legal notice and personal data page."""
    return render_template("legal.html")


@main_blueprint.app_errorhandler(404)
def page_not_found(error: Exception) -> tuple[str, int]:
    """Display the custom 404 page."""
    return render_template("404.html"), 404
