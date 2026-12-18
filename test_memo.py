import json
from pathlib import Path
import unittest

from memo import render


class MemoRendering(unittest.TestCase):
    def setUp(self):
        self.packet = json.loads(Path(__file__).with_name("example-packet.json").read_text())
        self.request = dict(issue="Fictional issue", jurisdiction="Fictional court", as_of="2026-01-02")
        self.ref = dict(citation="2026 EXAMPLE 1", para=17, quote="fictional paragraph demonstrates")
        self.draft = dict(answer=[dict(text="Fictional proposition.", sources=[self.ref])],
                          jurisprudence=[], analysis=[], verification_tasks=[])

    def test_renders_footnote_and_table_of_authorities(self):
        memo = render(self.request, self.packet, self.draft, "mcgill")
        self.assertIn("Fictional proposition.[^1]", memo)
        self.assertIn("[^1]: *Example Applicant v Example Respondent*, 2026 EXAMPLE 1 at para 17 [*Example Applicant*].", memo)
        self.assertIn("### Table of authorities", memo)

    def test_rejects_bad_pinpoint(self):
        self.ref["para"] = 18
        with self.assertRaisesRegex(ValueError, "Unsupported citation"):
            render(self.request, self.packet, self.draft, "mcgill")

    def test_rejects_invented_excerpt(self):
        self.ref["quote"] = "The court invented these words."
        with self.assertRaisesRegex(ValueError, "Unsupported citation"):
            render(self.request, self.packet, self.draft, "mcgill")

    def test_rejects_claim_without_citation(self):
        self.draft["answer"][0]["sources"] = []
        with self.assertRaisesRegex(ValueError, "missing its source"):
            render(self.request, self.packet, self.draft, "mcgill")


if __name__ == "__main__":
    unittest.main()
