"""Carga y validación del catálogo de prompts y de los textos de interfaz."""
import json
from pathlib import Path

PKG = Path(__file__).resolve().parent
ROOT = PKG.parent
LANGS = ("es", "en", "pt")
MAX_PROMPT_CHARS = 300  # límite de diseño del prompt en español (la fuente); las traducciones pueden ser algo más largas


def _json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def load():
    """Devuelve el catálogo listo para las plantillas.

    ``prompts`` es un dict ``id -> {tags, sensitive, es|en|pt: {t, p}}`` (t = título, p = prompt)
    y ``areas`` conserva el orden de presentación de la página y del PDF.
    """
    items = _json(ROOT / "catalog/prompts.json")
    areas = _json(ROOT / "catalog/areas.json")
    prompts = {}
    for it in items:
        prompts[it["id"]] = {
            "tags": it["tags"],
            "sensitive": it["sensitive"],
            **{l: {"t": it[l]["title"], "p": it[l]["prompt"]} for l in LANGS},
        }
    return {
        "areas": areas,
        "prompts": prompts,
        "ui": _json(PKG / "data/ui.json"),
        "icons": _json(PKG / "data/icons.json"),
    }


def validate(data=None):
    """Comprueba la coherencia del catálogo. Devuelve una lista de problemas (vacía = correcto)."""
    d = data or load()
    problems = []
    in_areas = [i for a in d["areas"] for i in a["ids"]]
    if len(in_areas) != len(set(in_areas)):
        problems.append("hay ids repetidos en areas.json")
    if set(in_areas) != set(d["prompts"]):
        problems.append("areas.json y prompts.json no tienen los mismos ids: %s" % sorted(set(in_areas) ^ set(d["prompts"])))
    for pid, p in d["prompts"].items():
        for l in LANGS:
            if not p[l]["t"].strip() or not p[l]["p"].strip():
                problems.append("%s: falta título o prompt en %s" % (pid, l))
            elif l == "es" and len(p[l]["p"]) > MAX_PROMPT_CHARS:
                problems.append("%s: el prompt en es tiene %d caracteres (máx. %d)" % (pid, len(p[l]["p"]), MAX_PROMPT_CHARS))
    for l in LANGS:
        missing = set(d["ui"]["es"]) - set(d["ui"][l])
        if missing:
            problems.append("ui.json: faltan en %s las claves %s" % (l, sorted(missing)))
    return problems


def warnings(data=None):
    """Avisos no bloqueantes: traducciones que superan el límite de longitud del original."""
    d = data or load()
    return ["%s: el prompt en %s tiene %d caracteres (objetivo %d)" % (pid, l, len(p[l]["p"]), MAX_PROMPT_CHARS)
            for pid, p in d["prompts"].items() for l in LANGS if l != "es" and len(p[l]["p"]) > MAX_PROMPT_CHARS]
