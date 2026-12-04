"""Run with: python -m unittest discover tests"""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import voice_check as vc  # noqa: E402

DATA, RULES = vc.compile_rules(os.path.join(ROOT, "rules.yml"))


def rules_hit(text, html=False):
    doc = vc.from_html("t", text) if html else vc.from_markdown("t", text)
    return {f.rule for f in vc.check(doc, RULES, DATA)}


class Errors(unittest.TestCase):
    def test_em_dash(self):
        self.assertIn("em-dash", rules_hit("We deliver — you see proof."))

    def test_double_hyphen_but_not_tables_or_comments(self):
        self.assertIn("double-hyphen", rules_hit("We deliver -- you see proof."))
        self.assertNotIn("double-hyphen", rules_hit("| a | b |\n|---|---|\n<!-- note -->"))

    def test_product_names(self):
        for wrong in ["OMID ID", "DirectAid", "AIDOS", "DoGood", "Campaign Plus"]:
            self.assertIn("product-names", rules_hit(f"Try {wrong} today."), wrong)
        for right in ["Omid ID", "Direct Aid", "AidOS", "Do Good", "Campaign+",
                      "aidos.com", "#DoGood"]:
            self.assertNotIn("product-names", rules_hit(f"Try {right} today."), right)

    def test_unfinished(self):
        self.assertIn("unfinished", rules_hit("Raised USD 7M (needs checking)."))

    def test_code_is_skipped(self):
        self.assertEqual(set(), rules_hit("Never write `delve` or `—`.\n\n```\nOMID ID -- x\n```"))

    def test_off_block_is_skipped(self):
        self.assertEqual(set(), rules_hit("<!-- voice-check: off -->\nOMID ID\n<!-- voice-check: on -->"))


class Warnings(unittest.TestCase):
    def test_ai_tells(self):
        self.assertIn("ai-tells", rules_hit("Let's delve into our seamless platform."))
        self.assertIn("not-x-but-y", rules_hit("It is not just aid, but dignity."))

    def test_dignity_and_urgency(self):
        self.assertIn("dignity", rules_hit("Help the needy this winter."))
        self.assertIn("fake-urgency", rules_hit("Only 100 items left in stock."))

    def test_spelling(self):
        self.assertIn("spelling-us", rules_hit("Our organisation runs a programme."))
        self.assertIn("spelling-us", rules_hit("Organisations get labelled jewellery."))
        self.assertNotIn("spelling-us", rules_hit("Our organization runs a program."))

    def test_sentence_case(self):
        self.assertIn("sentence-case", rules_hit("## People Waiting For Help"))
        for ok in ["## People waiting for help", "## Pick a package. We deliver it.",
                   "## Why Do Good uses Omid ID", "## BRAND FOUNDATION",
                   "## Verify Omid IDs", "## More FAQs", "## Ready to be an Atal?"]:
            self.assertNotIn("sentence-case", rules_hit(ok), ok)

    def test_html_meta_and_buttons(self):
        page = ('<html><head><title>Help Now</title>'
                '<meta name="description" content="Aid — fast"></head>'
                '<body><button>Support Now</button><script>var a="OMID ID"</script></body></html>')
        hits = rules_hit(page, html=True)
        self.assertIn("em-dash", hits)
        self.assertIn("sentence-case", hits)
        self.assertNotIn("product-names", hits)


class Vocabulary(unittest.TestCase):
    def test_swaps(self):
        self.assertIn("vocabulary", rules_hit("We empower beneficiaries with handicrafts."))
        self.assertNotIn("vocabulary", rules_hit("A local Atalan hero delivers handmade pieces."))


class CleanCopy(unittest.TestCase):
    def test_house_copy_passes(self):
        text = ("Pick a package. We deliver it. You see proof.\n"
                "Every recipient is verified with an Omid ID and aid arrives in 24 to 48 hours.")
        self.assertEqual(set(), rules_hit(text))


if __name__ == "__main__":
    unittest.main()
