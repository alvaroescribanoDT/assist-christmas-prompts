"""Builds the links that open Dynatrace Assist with a prompt already running.

Format (the same one the page uses in JavaScript):

    https://<host>/ui/intent/dynatrace.davis.copilot/ask-question#<encoded JSON>

where the JSON is ``{"prompt": "...", "execute": true}`` without spaces, encoded like
``encodeURIComponent`` (with ``!'()*`` also escaped).
"""
import json
import re
from urllib.parse import quote

INTENT_PATH = "/ui/intent/dynatrace.davis.copilot/ask-question"
_FULL_HOST = re.compile(r"[a-z0-9-]+(\.[a-z0-9-]+)*\.(dynatrace\.com|dynatracelabs\.com)")
_TENANT_ID = re.compile(r"[a-z0-9][a-z0-9-]{2,}")


def resolve_host(raw):
    """Turns what the user types into the host of the Dynatrace app.

    * ``abc12345``                         -> ``abc12345.apps.dynatrace.com``
    * ``https://abc12345.apps.dynatrace.com/...`` -> ``abc12345.apps.dynatrace.com``
    * ``abc12345.live.dynatrace.com``      -> ``abc12345.apps.dynatrace.com``
    * ``dynatracelabs.com`` domains        -> kept as they are

    Raises ``ValueError`` if it does not look like a valid tenant.
    """
    s = (raw or "").strip().lower()
    s = re.sub(r"^https?://", "", s)
    s = re.split(r"[/?#]", s)[0]
    if "." in s:
        s = re.sub(r"\.live\.dynatrace\.com$", ".apps.dynatrace.com", s)
        if _FULL_HOST.fullmatch(s):
            return s
        raise ValueError("Invalid tenant: %r" % raw)
    if _TENANT_ID.fullmatch(s):
        return "%s.apps.dynatrace.com" % s
    raise ValueError("Invalid tenant: %r" % raw)


def build_link(host, prompt):
    """Assist link that opens ``host`` with ``prompt`` already written and running."""
    payload = json.dumps({"prompt": prompt, "execute": True}, ensure_ascii=False, separators=(",", ":"))
    # quote(safe="") leaves only A-Za-z0-9 _ . - ~ unescaped, like encodeURIComponent
    # after escaping !'()* by hand
    return "https://%s%s#%s" % (host, INTENT_PATH, quote(payload, safe=""))


def short_id(host):
    """First segment of the host (``abc12345``), sanitised for use in file names."""
    return re.sub(r"[^a-z0-9-]", "", host.split(".")[0])
