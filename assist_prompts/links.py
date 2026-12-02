"""Construcción de los enlaces que abren Dynatrace Assist con un prompt ya ejecutado.

Formato (el mismo que usa la página en JavaScript):

    https://<host>/ui/intent/dynatrace.davis.copilot/ask-question#<JSON codificado>

donde el JSON es ``{"prompt": "...", "execute": true}`` sin espacios y codificado como
``encodeURIComponent`` (con ``!'()*`` también escapados).
"""
import json
import re
from urllib.parse import quote

INTENT_PATH = "/ui/intent/dynatrace.davis.copilot/ask-question"
_FULL_HOST = re.compile(r"[a-z0-9-]+(\.[a-z0-9-]+)*\.(dynatrace\.com|dynatracelabs\.com)")
_TENANT_ID = re.compile(r"[a-z0-9][a-z0-9-]{2,}")


def resolve_host(raw):
    """Convierte lo que escribe el usuario en el host de la app de Dynatrace.

    * ``abc12345``                         -> ``abc12345.apps.dynatrace.com``
    * ``https://abc12345.apps.dynatrace.com/...`` -> ``abc12345.apps.dynatrace.com``
    * ``abc12345.live.dynatrace.com``      -> ``abc12345.apps.dynatrace.com``
    * dominios ``dynatracelabs.com``       -> se respetan

    Lanza ``ValueError`` si no parece un tenant válido.
    """
    s = (raw or "").strip().lower()
    s = re.sub(r"^https?://", "", s)
    s = re.split(r"[/?#]", s)[0]
    if "." in s:
        s = re.sub(r"\.live\.dynatrace\.com$", ".apps.dynatrace.com", s)
        if _FULL_HOST.fullmatch(s):
            return s
        raise ValueError("Tenant no válido: %r" % raw)
    if _TENANT_ID.fullmatch(s):
        return "%s.apps.dynatrace.com" % s
    raise ValueError("Tenant no válido: %r" % raw)


def build_link(host, prompt):
    """Enlace de Assist que abre ``host`` con ``prompt`` ya escrito y ejecutado."""
    payload = json.dumps({"prompt": prompt, "execute": True}, ensure_ascii=False, separators=(",", ":"))
    # quote(safe="") deja sin escapar solo A-Za-z0-9 _ . - ~, igual que encodeURIComponent
    # tras escapar a mano !'()*
    return "https://%s%s#%s" % (host, INTENT_PATH, quote(payload, safe=""))


def short_id(host):
    """Primer segmento del host (``abc12345``), saneado para usarlo en nombres de archivo."""
    return re.sub(r"[^a-z0-9-]", "", host.split(".")[0])
