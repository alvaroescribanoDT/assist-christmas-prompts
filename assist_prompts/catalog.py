"""Loading and validation of the prompt catalog and the interface texts."""
import json
from pathlib import Path

PKG = Path(__file__).resolve().parent
ROOT = PKG.parent
LANGS = ("es", "en", "pt")
MAX_PROMPT_CHARS = 300  # design limit for each prompt, in all three languages


def _json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def load():
    """Returns the catalog ready for the templates.

    ``prompts`` is a dict ``id -> {tags, sensitive, es|en|pt: {t, p}}`` (t = title, p = prompt)
    and ``areas`` keeps the display order of the page and the PDF.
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
    """Checks the catalog is consistent. Returns a list of problems (empty = correct)."""
    d = data or load()
    problems = []
    in_areas = [i for a in d["areas"] for i in a["ids"]]
    if len(in_areas) != len(set(in_areas)):
        problems.append("there are repeated ids in areas.json")
    if set(in_areas) != set(d["prompts"]):
        problems.append("areas.json and prompts.json do not have the same ids: %s" % sorted(set(in_areas) ^ set(d["prompts"])))
    for pid, p in d["prompts"].items():
        for l in LANGS:
            if not p[l]["t"].strip() or not p[l]["p"].strip():
                problems.append("%s: missing title or prompt in %s" % (pid, l))
            elif len(p[l]["p"]) > MAX_PROMPT_CHARS:
                problems.append("%s: the %s prompt has %d characters (max. %d)" % (pid, l, len(p[l]["p"]), MAX_PROMPT_CHARS))
    for l in LANGS:
        missing = set(d["ui"]["es"]) - set(d["ui"][l])
        if missing:
            problems.append("ui.json: %s is missing the keys %s" % (l, sorted(missing)))
    return problems

