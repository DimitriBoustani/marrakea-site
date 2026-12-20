"""Forward valid contact requests to a Make webhook."""

import json
import logging
from urllib import request as urllib_request
from urllib.error import URLError

logger = logging.getLogger(__name__)
WEBHOOK_TIMEOUT_SECONDS = 5


def send_to_webhook(webhook_url: str, payload: dict[str, str]) -> bool:
    """Send the payload as JSON to the webhook.

    Returns:
        True when the webhook accepted the request, False otherwise.
        Nothing is sent when no webhook is configured.
    """
    if not webhook_url.startswith("https://"):
        return False
    body = json.dumps(payload).encode("utf-8")
    http_request = urllib_request.Request(
        webhook_url, data=body, headers={"Content-Type": "application/json"}
    )
    try:
        with urllib_request.urlopen(  # nosec B310 - https only, checked above
            http_request, timeout=WEBHOOK_TIMEOUT_SECONDS
        ) as response:
            return 200 <= response.status < 300
    except (URLError, TimeoutError) as error:
        logger.warning("Webhook delivery failed: %s", error)
        return False
