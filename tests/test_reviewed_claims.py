import copy
import json
from pathlib import Path
import unittest

from scripts.validate import REVIEWED_MEMO, REVIEW_RECORD, reviewed_claim_errors

ROOT = Path(__file__).resolve().parents[1]


class ReviewedClaimTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.memo = (ROOT / REVIEWED_MEMO).read_text(encoding="utf-8")
        cls.record = json.loads((ROOT / REVIEW_RECORD).read_text(encoding="utf-8"))

    def test_reviewed_memo_and_unrelated_edit_pass(self):
        self.assertEqual(reviewed_claim_errors(self.memo, self.record), [])
        self.assertEqual(reviewed_claim_errors(self.memo + "\nEditorial appendix.\n", self.record), [])

    def test_historical_claim_does_not_pass_with_a_valid_source_link(self):
        reviewed = self.record["claims"]["listing-notice"]["text"]
        # Verbatim material sentence from the original example at 240687f.
        historical = (
            "3. **Lloyd's Joint War Committee listed-areas designation.** "
            "Inclusion of the Red Sea / Gulf of Aden / specific approaches as listed "
            "areas triggers additional premium and notification requirements in standard contracts."
        )
        stale = self.memo.replace(reviewed, historical, 1)
        self.assertNotEqual(stale, self.memo)
        self.assertRegex(reviewed_claim_errors(stale, self.record)[0], r"listing-notice:.*re-check")

    def test_required_claims_cannot_be_omitted_or_duplicated(self):
        line = self.record["claims"]["voyage-quote"]["text"]
        for memo in (self.memo.replace(line, "", 1), self.memo + "\n" + line):
            with self.subTest(length=len(memo)):
                self.assertRegex(reviewed_claim_errors(memo, self.record)[0], r"voyage-quote:")
        record = copy.deepcopy(self.record)
        del record["claims"]["voyage-quote"]
        self.assertTrue(reviewed_claim_errors(self.memo, record))

    def test_requires_evidence_locator_and_classification(self):
        record = copy.deepcopy(self.record)
        record["source"]["locator"] = ""
        self.assertTrue(reviewed_claim_errors(self.memo, record))
        record = copy.deepcopy(self.record)
        record["claims"]["listing-notice"]["classification"] = "automatic-premium"
        self.assertRegex(reviewed_claim_errors(self.memo, record)[0], r"listing-notice:.*classification")
        source_link = self.record["source"]["url"]
        self.assertTrue(reviewed_claim_errors(self.memo.replace(source_link, ""), self.record))


    def test_new_unreviewed_claim_is_held_even_when_protected_lines_stay_intact(self):
        changed = self.memo.replace("## Bottom line\n", "## Bottom line\n\n"
                             'Listing automatically increases the premium; apply the additional charge now.' "\n", 1)
        self.assertNotEqual(changed, self.memo)
        self.assertTrue(any("Bottom line: decision section" in item
                            for item in reviewed_claim_errors(changed, self.record)))

    def test_decision_section_cannot_be_split_by_another_top_level_heading(self):
        changed = self.memo.replace("## Bottom line\n", "## Bottom line\n\n## New subsection\n", 1)
        self.assertNotEqual(changed, self.memo)
        self.assertTrue(any("Bottom line: decision section" in item
                            for item in reviewed_claim_errors(changed, self.record)))
