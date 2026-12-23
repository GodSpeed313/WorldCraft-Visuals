"""AUTH-025: output contract "imp-001-text-v3" is v2 plus one outer code fence set aside.

Every text here is synthetic and built in this file from the shared fixtures. The contract identifiers
are written as literals on purpose, as in the v2 tests. The fence is built at run time.
"""

from __future__ import annotations

import json
import unittest

from proposer.m2_validate import INVALID, VALID, validate_output
from proposer.tests.m2_support import load_cards, no_fusion_text, pair_file, proposal_text

LEGACY = "imp-001-m2"
V2 = "imp-001-text-v2"
V3 = "imp-001-text-v3"
ALL = (LEGACY, V2, V3)
F = "`" * 3
HEADER_DETAIL = "the first non-empty line must be 'OUTCOME: proposal' or 'OUTCOME: no-fusion'"


def fence(text, tag="text"):
    return f"{F}{tag}\n{text}\n{F}"


def crlf(text):
    return text.replace("\n", "\r\n")


class V3TestCase(unittest.TestCase):
    def setUp(self):
        self.a, self.b = load_cards()
        self.id_a, self.id_b = self.a.properties[0].id, self.b.properties[0].id
        self.ids = f"{self.id_a}, {self.id_b}"

    def run_contract(self, text, contract, stop="end_turn"):
        return validate_output(text, self.a, self.b, stop, contract=contract)

    def v2(self, text):
        return self.run_contract(text, V2)

    def v3(self, text, stop="end_turn"):
        return self.run_contract(text, V3, stop)

    def check(self, result, name):
        return next(c for c in result["checks"] if c["name"] == name)

    # --- synthetic layouts ---
    def report(self):
        return no_fusion_text(self.a, self.b)

    def multiline_report(self):
        cands = "\n".join(f"CANDIDATE {i}: Mechanism: idea {i} is its own idea\nFailed test(s): 2\nProperty ids: {self.ids}"
                          for i in (1, 2, 3))
        return no_fusion_text(self.a, self.b, cands=cands)

    def pair_json(self):
        return json.dumps(pair_file(self.a, self.b), indent=1)

    def proposal(self, pair_section=None, **over):
        """The shared proposal fixture; `pair_section` swaps out its whole PAIR FILE section."""
        text = proposal_text(self.a, self.b, **over)
        if pair_section is None:
            return text
        default = "PAIR FILE:\n" + self.pair_json()
        assert text.count(default) == 1
        return text.replace(default, pair_section)

    def fenced_pair(self, same_line=False, close=True, tag="json"):
        gap = " " if same_line else "\n"
        return f"PAIR FILE:{gap}{F}{tag}\n{self.pair_json()}" + (f"\n{F}" if close else "")

    def assertValid(self, result):
        self.assertEqual(result["verdict"], VALID, result["failed_checks"])

    def assertFaulty(self, result, why):
        self.assertEqual(result["verdict"], INVALID)
        chk = self.check(result, "outer_fence")
        self.assertFalse(chk["passed"], chk["detail"])
        self.assertIn(why, chk["detail"])
        self.assertIn("nothing was removed", chk["detail"])
        self.assertIn("template_structure", result["failed_checks"])
        self.assertIsNone(result["parsed"])


# --- Part 5.1: the table ------------------------------------------------------

class ContractTableTests(V3TestCase):
    def rows(self):
        report, multi = self.report(), self.multiline_report()
        prop = self.proposal()
        inner_pair = self.proposal(pair_section=self.fenced_pair())
        ok, no = VALID, INVALID
        empty_field = no_fusion_text(self.a, self.b, 1, cands=f"CANDIDATE 1: a mechanism\nFailed test(s):\n{F}\n{F}\n"
                                                              f"Property ids: {self.ids}")
        return (
            ("plain valid no-fusion report", report, (ok, ok, ok)),
            ("M2 layout (multiline candidates)", multi, (no, ok, ok)),
            ("M3 layout (whole output in a text fence)", fence(report), (no, no, ok)),
            ("both layouts together", fence(multi), (no, no, ok)),
            ("plain valid proposal", prop, (ok, ok, ok)),
            ("proposal in an outer fence", fence(prop), (no, no, ok)),
            ("outer fence and a fenced JSON pair file inside", fence(inner_pair), (no, no, ok)),
            ("M3 layout with CRLF line endings", crlf(fence(report)), (no, no, ok)),
            ("opening fence only", f"{F}text\n{report}", (no, no, no)),
            ("text before the fence", "Here it is.\n" + fence(report), (no, no, no)),
            ("text after the fence", fence(report) + "\nThat is all.", (no, no, no)),
            ("two outer fences", fence(report) + "\n" + fence(report), (no, no, no)),
            ("second fenced block inside the outer fence", fence(report + "\n" + fence("unrelated")), (no, no, no)),
            ("second fenced block after the outer fence", fence(report) + "\n" + fence("unrelated"), (no, no, no)),
            ("a required candidate field holds only fence delimiters", fence(empty_field), (no, no, no)),
            ("fenced block outside the PAIR FILE section", fence(self.proposal(unc="DISCLOSED UNCERTAINTIES:\n" + fence("none"))),
             (no, no, no)),
            ("pair-file fence not closed", fence(self.proposal(pair_section=self.fenced_pair(close=False))), (no, no, no)),
            ("other text on the opening fence line", fence(report, "text of the report"), (no, no, no)),
            ("other text inside the fence before the header", fence("Here it is.\n" + report), (no, no, no)),
            ("empty output", "", (no, no, no)),
            ("empty fence", f"{F}\n{F}", (no, no, no)),
        )

    def test_the_table(self):
        for label, text, wanted in self.rows():
            for contract, want in zip(ALL, wanted):
                with self.subTest(row=label, contract=contract):
                    r = self.run_contract(text, contract)
                    self.assertEqual(r["verdict"], want, r["checks"])

    def test_a_truncated_fenced_report_is_invalid_under_every_contract(self):
        for contract in ALL:
            with self.subTest(contract=contract):
                r = self.run_contract(fence(self.report()), contract, "max_tokens")
                self.assertEqual(r["verdict"], INVALID)
                self.assertIn("complete_output", r["failed_checks"])


# --- Part 4.1 and 4.2: each fence rule ----------------------------------------

class FenceRuleTests(V3TestCase):
    def test_a_fence_is_recognized_by_the_first_non_blank_line_and_blank_lines_around_it_are_allowed(self):
        for text in ("\n \t\n" + fence(self.report()) + "\n\n", fence("\n" + self.report() + "\n")):
            self.assertValid(self.v3(text))

    def test_the_opening_line_may_hold_optional_letters_and_trailing_spaces_or_tabs(self):
        for opening in (F, F + "text", F + "Markdown", F + "text  \t", F + " \t"):
            with self.subTest(opening=repr(opening)):
                self.assertValid(self.v3(f"{opening}\n{self.report()}\n{F}"))

    def test_any_other_opening_line_is_faulty(self):
        for opening in (F + " text", F + "text x", F + "c++", F + "`", F + "text" + F):
            with self.subTest(opening=repr(opening)):
                self.assertFaulty(self.v3(f"{opening}\n{self.report()}\n{F}"), "the opening line")

    def test_the_closing_line_may_hold_trailing_spaces_or_tabs_only(self):
        self.assertValid(self.v3(f"{F}\n{self.report()}\n{F} \t "))
        for closing in (F + "text", F + " done", "  " + F, F + "`", "done " + F):
            with self.subTest(closing=repr(closing)):
                self.assertFaulty(self.v3(f"{F}\n{self.report()}\n{closing}"), "not a closing fence")

    def test_a_missing_closing_fence_is_faulty_even_when_the_opening_line_is_the_only_line(self):
        for text in (f"{F}text\n{self.report()}", F, f"\n{F}\n\n"):
            with self.subTest(text=text[:20]):
                self.assertFaulty(self.v3(text), "not a closing fence")

    def test_a_no_fusion_report_may_hold_no_fence_like_line_inside(self):
        for extra in (F, "see " + F + " here", F + "json"):
            with self.subTest(extra=extra):
                self.assertFaulty(self.v3(fence(self.report() + "\n" + extra)), "only a proposal")
        # even a well-placed pair of fences under proposal headings does not make a report a proposal
        smuggled = f"{self.report()}\nPAIR FILE: {F}\n{{}}\n{F}\nCAUSAL EXPLANATION: x"
        self.assertFaulty(self.v3(fence(smuggled)), "only a proposal")

    def test_the_pair_file_fence_may_start_on_the_marker_line_or_below_it(self):
        for same_line in (True, False):
            for tag in ("json", ""):
                with self.subTest(same_line=same_line, tag=tag):
                    r = self.v3(fence(self.proposal(pair_section=self.fenced_pair(same_line, tag=tag))))
                    self.assertValid(r)
                    self.assertEqual(r["parsed"], self.v2(self.proposal())["parsed"])

    def test_two_pair_file_fences_are_faulty(self):
        doubled = self.fenced_pair() + f"\n{F}\n{F}"
        self.assertFaulty(self.v3(fence(self.proposal(pair_section=doubled))), "matched pair")

    def test_a_matched_pair_outside_the_pair_file_section_is_faulty(self):
        for over in ({"causal": "CAUSAL EXPLANATION:\n" + fence("x", "")},
                     {"head": "OUTCOME: proposal\n" + fence("x", "")},
                     {"unc": "DISCLOSED UNCERTAINTIES: none\n" + fence("x", "")}):
            with self.subTest(section=next(iter(over))):
                self.assertFaulty(self.v3(fence(self.proposal(**over))), "matched pair")

    def test_a_pair_that_does_not_enclose_the_whole_pair_file_is_faulty(self):
        for pair in (f"PAIR FILE: see below\n{F}json\n{self.pair_json()}\n{F}",
                     f"PAIR FILE:\n{F}json\n{self.pair_json()}\n{F}\nand a note",
                     f"PAIR FILE:\n{self.pair_json()}\n{F}\n{F}\nnote"):
            with self.subTest(pair=pair[:30]):
                self.assertFaulty(self.v3(fence(self.proposal(pair_section=pair))), "matched pair")

    def test_a_malformed_pair_file_fence_line_is_faulty(self):
        for pair in (f"PAIR FILE:\n{F}json please\n{self.pair_json()}\n{F}",
                     f"PAIR FILE:\n{F}json\n{self.pair_json()}\n{F} end",
                     f"PAIR FILE: {F}{self.pair_json()}{F}"):
            with self.subTest(pair=pair[:30]):
                self.assertFaulty(self.v3(fence(self.proposal(pair_section=pair))), "matched pair")

    def test_three_backticks_anywhere_in_a_line_count_as_fence_like(self):
        self.assertFaulty(self.v3(fence(self.proposal(unc=f"DISCLOSED UNCERTAINTIES: the {F} marks"))), "matched pair")
        inline = no_fusion_text(self.a, self.b, 1, cands=f"CANDIDATE 1: m; failed test(s): {F}; property ids: {self.ids}")
        self.assertFaulty(self.v3(fence(inline)), "only a proposal")

    def test_a_faulty_fence_removes_nothing(self):
        r = self.v3(f"{F}text\n{self.report()}\nafterword")
        self.assertIn(f"found line 1: '{F}text'", self.check(r, "template_structure")["detail"])

    def test_unfenced_output_keeps_the_v2_tolerance_of_stray_fence_lines(self):
        r = self.v3(self.report() + "\n" + F)
        self.assertEqual((r["verdict"], r["failed_checks"]), (self.v2(self.report() + "\n" + F)["verdict"], []))
        self.assertIn("absent", self.check(r, "outer_fence")["detail"])


# --- Part 4.3 and 4.4: recording and detail ------------------------------------

class RecordingTests(V3TestCase):
    def test_every_v3_result_carries_the_outer_fence_check_and_the_label(self):
        cases = (("absent", self.report(), True), ("set aside", fence(self.report()), True),
                 ("faulty", f"{F}\n{self.report()}", False), ("absent", "", True), ("absent", "not an output", True),
                 ("set aside", fence("OUTCOME: proposal"), True),
                 ("set aside", fence(self.report() + "\n" + self.proposal()), None))
        for word, text, passed in cases:
            with self.subTest(text=text[:25], word=word):
                r = self.v3(text)
                self.assertEqual(r["contract"], V3)
                hits = [c for c in r["checks"] if c["name"] == "outer_fence"]
                self.assertEqual(len(hits), 1)
                if passed is not None:
                    self.assertEqual(hits[0]["passed"], passed)
                    self.assertTrue(hits[0]["detail"].startswith(word), hits[0]["detail"])

    def test_the_set_aside_detail_names_the_two_lines(self):
        detail = self.check(self.v3("\n" + fence("OUTCOME: no-fusion")), "outer_fence")["detail"]
        self.assertIn("lines 2 and 4", detail)

    def test_the_other_contracts_carry_no_outer_fence_check(self):
        for contract in (LEGACY, V2):
            names = [c["name"] for c in self.run_contract(fence(self.report()), contract)["checks"]]
            self.assertNotIn("outer_fence", names)

    def header_detail(self, text, contract=V3):
        return self.check(self.run_contract(text, contract), "template_structure")["detail"]

    def test_a_failed_header_check_names_the_line_number_and_the_first_80_characters(self):
        long = "x" * 80 + "TAIL"
        self.assertEqual(self.header_detail("\n\n" + long), f"{HEADER_DETAIL}; found line 3: '{'x' * 80}'")
        self.assertEqual(self.header_detail(fence("Here it is.\n" + self.report())),
                         f"{HEADER_DETAIL}; found line 2: 'Here it is.'")
        self.assertEqual(self.header_detail("  \n"), f"{HEADER_DETAIL}; the output has no non-empty line")

    def test_the_header_detail_is_unchanged_under_the_other_contracts(self):
        for contract in (LEGACY, V2):
            self.assertEqual(self.header_detail("Here it is.", contract), HEADER_DETAIL)


# --- Part 4.5 and 4.6: content checks and grammars ------------------------------

class ContentCheckTests(V3TestCase):
    def assertSameDefect(self, plain, check):
        under_v2, fenced = self.v2(plain), self.v3(fence(plain))
        self.assertIn(check, under_v2["failed_checks"])
        self.assertEqual(fenced["failed_checks"], under_v2["failed_checks"])
        self.assertTrue(self.check(fenced, "outer_fence")["passed"])

    def test_an_unknown_property_id_still_fails(self):
        cands = f"CANDIDATE 1: m; failed test(s): 2; property ids: {self.a.slug}.not_a_property"
        self.assertSameDefect(no_fusion_text(self.a, self.b, 1, cands=cands), "candidate_property_ids_valid")

    def test_a_missing_label_still_fails(self):
        cands = "CANDIDATE 1: m; failed test(s): 2"
        self.assertSameDefect(no_fusion_text(self.a, self.b, 1, cands=cands), "candidate_labels_well_formed")

    def test_a_missing_limitation_source_still_fails(self):
        self.assertSameDefect(self.proposal(lims="LIMITATION SOURCES:\n  none given"), "limitations_sourced")

    def test_a_multiline_report_is_read_with_the_v2_candidate_grammar(self):
        r = self.v3(self.multiline_report())
        self.assertValid(r)
        self.assertTrue(self.check(r, "candidate_labels_well_formed")["passed"])
        self.assertEqual(r["parsed"]["candidates"][0]["mechanism"], "idea 1 is its own idea")

    def test_levels_are_read_with_the_v2_grammar(self):
        comma = self.proposal(levels="DECLARED LEVELS: shared structure 3, emergence 2")
        self.assertValid(self.v3(comma))
        junk = self.proposal(levels="DECLARED LEVELS: shared structure 3; emergence 2 (high)")
        r = self.v3(junk)
        self.assertIn("declared_levels_present", r["failed_checks"])
        self.assertIn("one separator", self.check(r, "declared_levels_present")["detail"])

    def test_for_unfenced_text_v3_and_v2_agree(self):
        texts = (self.report(), self.multiline_report(), self.proposal(), self.proposal(pair_section=self.fenced_pair()),
                 self.proposal(levels="DECLARED LEVELS: shared structure 3\nemergence 2"),
                 self.proposal(levels="DECLARED LEVELS: emergence 2"), self.report() + "\n" + F, "", "nonsense",
                 no_fusion_text(self.a, self.b, 1, cands="CANDIDATE 1: m; failed test(s): 2"), "  " + F + "\nx")
        for text in texts:
            with self.subTest(text=text[:40]):
                old, new = self.v2(text), self.v3(text)
                for key in ("verdict", "outcome_type", "failed_checks", "parsed"):
                    self.assertEqual(new[key], old[key], key)

    def test_a_fenced_output_parses_to_the_same_fields_as_the_unfenced_one(self):
        for plain in (self.report(), self.multiline_report(), self.proposal()):
            self.assertEqual(self.v3(fence(plain))["parsed"], self.v2(plain)["parsed"])


if __name__ == "__main__":
    unittest.main()
