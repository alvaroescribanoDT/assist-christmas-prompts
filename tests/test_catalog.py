import unittest

from assist_prompts import catalog


class Catalog(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = catalog.load()

    def test_sin_problemas(self):
        self.assertEqual(catalog.validate(self.d), [])

    def test_cada_prompt_esta_en_un_area(self):
        in_areas = [i for a in self.d["areas"] for i in a["ids"]]
        self.assertEqual(sorted(in_areas), sorted(self.d["prompts"]))

    def test_navidad_va_primero(self):
        self.assertEqual(self.d["areas"][0]["id"], "xmas")

    def test_los_prompts_son_de_solo_lectura(self):
        # Los prompts piden analizar/consultar; no deben pedir cambios en el entorno.
        verbos = ("elimina", "borra", "crea ", "modifica", "reinicia", "despliega", "delete", "restart")
        for pid, p in self.d["prompts"].items():
            txt = p["es"]["p"].lower()
            for v in verbos:
                self.assertNotIn(v, txt, "%s contiene «%s»" % (pid, v.strip()))

    def test_textos_de_ui_completos(self):
        for lang in ("en", "pt"):
            self.assertFalse(set(self.d["ui"]["es"]) - set(self.d["ui"][lang]), lang)

    def test_sin_identificadores_de_tenants_reales(self):
        # Un tenant tiene la forma «3 letras + 5 cifras». Solo se admiten los de ejemplo.
        import json
        import re
        blob = json.dumps(self.d, ensure_ascii=False).lower()
        found = set(re.findall(r"\b[a-z]{3}\d{5}\b", blob))
        self.assertEqual(found - {"abc12345", "xyz98765"}, set())


if __name__ == "__main__":
    unittest.main()
