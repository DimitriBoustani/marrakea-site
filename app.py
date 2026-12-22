"""Marrakea website: application entry point.

Development: python app.py  (http://127.0.0.1:5000)
Production:  gunicorn app:app
"""

import os
import secrets

from flask import Flask, Response

from controllers.main_controller import main_blueprint

# Only resources served by the site itself are allowed.
CONTENT_SECURITY_POLICY = (
    "default-src 'self'; img-src 'self'; style-src 'self'; script-src 'self'; "
    "font-src 'self'; connect-src 'self'; form-action 'self'; base-uri 'self'; "
    "frame-ancestors 'none'"
)


def create_app(test_config: dict | None = None) -> Flask:
    """Create and configure the Flask application.

    Args:
        test_config: optional settings that override the defaults (used by tests).
    """
    app = Flask(__name__)
    app.config.update(
        # The secret key signs the session cookie that stores the CSRF token.
        SECRET_KEY=os.environ.get("SECRET_KEY", secrets.token_hex(32)),
        # Optional Make webhook that receives valid contact requests.
        MAKE_WEBHOOK_URL=os.environ.get("MAKE_WEBHOOK_URL", ""),
        # Optional Tally form offered as an alternative to the contact form.
        TALLY_FORM_URL=os.environ.get("TALLY_FORM_URL", ""),
        # True when the site is exported as static files (demo without a server).
        STATIC_EXPORT=False,
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        MAX_CONTENT_LENGTH=64 * 1024,
    )
    if test_config:
        app.config.update(test_config)

    app.register_blueprint(main_blueprint)

    @app.after_request
    def add_security_headers(response: Response) -> Response:
        """Attach the security headers to every response."""
        response.headers["Content-Security-Policy"] = CONTENT_SECURITY_POLICY
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        return response

    return app


app = create_app()

if __name__ == "__main__":
    # Debug mode shows detailed errors: it must stay off in production.
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
