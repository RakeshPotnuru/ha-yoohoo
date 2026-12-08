"""Constants for the Yoohoo integration."""

from __future__ import annotations

import re
from typing import Final

DOMAIN: Final = "yoohoo"

CONF_URL: Final = "url"

# A Yoohoo custom webhook link: <supabase>/functions/v1/webhook/<64 hex characters>.
LINK_PATTERN: Final = re.compile(r"^https?://[^\s/]+(?:/[^\s]*)?/webhook/[a-f0-9]{64}/?$")

# Each level is a `status` word Yoohoo's custom webhook understands (customStatus in
# packages/shared/src/webhook.ts). The Shortcuts action sends the same words.
LEVELS: Final = {
    "quiet": "info",
    "needs_me": "waiting",
    "wrong": "failed",
    "all_good": "ok",
    # The old name for quiet, from when quiet alerts waited for an evening roundup.
    # Kept so automations saved before 0.2.0 keep working; not offered in the picker.
    "roundup": "info",
}
DEFAULT_LEVEL: Final = "quiet"

ATTR_CONFIG_ENTRY_ID: Final = "config_entry_id"
ATTR_TITLE: Final = "title"
ATTR_MESSAGE: Final = "message"
ATTR_LEVEL: Final = "level"
ATTR_GROUP: Final = "group"
ATTR_URL: Final = "url"

SERVICE_SEND_ALERT: Final = "send_alert"

TIMEOUT_SECONDS: Final = 10
