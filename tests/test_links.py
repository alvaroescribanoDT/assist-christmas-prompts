import unittest

from assist_prompts.links import build_link, resolve_host, short_id


class ResolveHost(unittest.TestCase):
    def test_id(self):
        self.assertEqual(resolve_host("abc12345"), "abc12345.apps.dynatrace.com")

    def test_normalises_case_and_spaces(self):
        self.assertEqual(resolve_host("  ABC12345 "), "abc12345.apps.dynatrace.com")

    def test_full_url(self):
        self.assertEqual(resolve_host("https://abc12345.apps.dynatrace.com/ui/apps"), "abc12345.apps.dynatrace.com")

    def test_live_becomes_apps(self):
        self.assertEqual(resolve_host("abc12345.live.dynatrace.com"), "abc12345.apps.dynatrace.com")

    def test_dynatracelabs(self):
        self.assertEqual(resolve_host("abc12345.dev.apps.dynatracelabs.com"), "abc12345.dev.apps.dynatracelabs.com")

    def test_invalid(self):
        for bad in ("", "ab", "evil.example.com", "abc12345.apps.dynatrace.com.evil.io", "abc_123"):
            with self.assertRaises(ValueError, msg=bad):
                resolve_host(bad)

    def test_short_id(self):
        self.assertEqual(short_id("abc12345.apps.dynatrace.com"), "abc12345")


class BuildLink(unittest.TestCase):
    def test_format(self):
        self.assertEqual(
            build_link("abc12345.apps.dynatrace.com", "a b"),
            "https://abc12345.apps.dynatrace.com/ui/intent/dynatrace.davis.copilot/ask-question"
            "#%7B%22prompt%22%3A%22a%20b%22%2C%22execute%22%3Atrue%7D",
        )

    def test_escapes_like_encodeURIComponent(self):
        link = build_link("h.apps.dynatrace.com", "¿Qué (pasa)! *hoy*'s?")
        fragment = link.split("#", 1)[1]
        for ch in "!'()* ¿é?":
            self.assertNotIn(ch, fragment)
        self.assertIn("%C2%BF", fragment)  # ¿ in UTF-8
        self.assertIn("%28", fragment)
        self.assertIn("%2A", fragment)


if __name__ == "__main__":
    unittest.main()
