"""Export the site as static files for the GitHub Pages demo: python freeze.py

The output goes to the "build" folder. Forms are handled in JavaScript only
in this export, because GitHub Pages cannot run the Flask server.
"""

from flask_frozen import Freezer

from app import create_app

app = create_app(
    {
        "STATIC_EXPORT": True,
        "FREEZER_RELATIVE_URLS": True,
        "FREEZER_DESTINATION": "build",
        "FREEZER_IGNORE_404_NOT_FOUND": True,
    }
)
freezer = Freezer(app, with_no_argument_rules=False, log_url_for=False)


@freezer.register_generator
def pages():  # type: ignore[no-untyped-def]
    """Export the home page and the legal notice page."""
    yield "main.home", {}
    yield "main.legal_notice", {}


if __name__ == "__main__":
    freezer.freeze()
    print("Static site written to ./build")
