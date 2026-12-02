import unittest

from assist_prompts import catalog


class Catalog(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = catalog.load()

    def test_no_problems(self):
        self.assertEqual(catalog.validate(self.d), [])

    def test_every_prompt_is_in_an_area(self):
        in_areas = [i for a in self.d["areas"] for i in a["ids"]]
        self.assertEqual(sorted(in_areas), sorted(self.d["prompts"]))

    def test_christmas_comes_first(self):
        self.assertEqual(self.d["areas"][0]["id"], "xmas")

    def test_prompts_are_read_only(self):
        # Prompts ask to analyse/query; they must not ask for changes in the environment.
        verbos = ("elimina", "borra", "crea ", "modifica", "reinicia", "despliega", "delete", "restart")
        for pid, p in self.d["prompts"].items():
            txt = p["es"]["p"].lower()
            for v in verbos:
                self.assertNotIn(v, txt, "%s contains “%s”" % (pid, v.strip()))

    def test_ui_texts_complete(self):
        for lang in ("en", "pt"):
            self.assertFalse(set(self.d["ui"]["es"]) - set(self.d["ui"][lang]), lang)

    def test_no_real_tenant_ids(self):
        # A tenant looks like "3 letters + 5 digits". Only the example ones are allowed.
        import json
        import re
        blob = json.dumps(self.d, ensure_ascii=False).lower()
        found = set(re.findall(r"\b[a-z]{3}\d{5}\b", blob))
        self.assertEqual(found - {"abc12345", "xyz98765"}, set())


if __name__ == "__main__":
    unittest.main()
