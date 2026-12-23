"""AUTH-020: the successor text contract "imp-001-text-v2" and the explicit contract selector.

Every text here is synthetic and built in this file. The M2 evidence is neither read nor copied:
the fixtures reproduce the LAYOUT of the frozen M2 output (multiline mechanisms, labels that start
lines), not its words. The two contract identifiers are written as literals on purpose, so that a
missing constant fails a test of its own instead of breaking the import of the whole file.
"""

from __future__ import annotations

import inspect
import unittest

from proposer.m2_validate import INVALID, VALID, _LIMITATION_RE, validate_output
from proposer.tests.m2_support import load_cards, no_fusion_text, proposal_text

LEGACY = "imp-001-m2"
V2 = "imp-001-text-v2"
DOT = chr(0x2022)                        # the bullet character, built at run time to keep this file ASCII
NBSP = chr(0x00A0)
FF = chr(0x000C)
BULLETS = ("-", "*", DOT)
CAND_CHECKS = ("candidate_count_and_numbering", "candidate_labels_well_formed", "candidates_each_rejected",
               "candidate_property_ids_valid", "candidates_distinct", "fewer_than_three_explained")


def crlf(text):
    return text.replace("\n", "\r\n")


class ContractTestCase(unittest.TestCase):
    def setUp(self):
        self.a, self.b = load_cards()
        self.id_a, self.id_b = self.a.properties[0].id, self.b.properties[0].id
        self.ids = f"{self.id_a}, {self.id_b}"

    def run_contract(self, text, contract, stop="end_turn"):
        return validate_output(text, self.a, self.b, stop, contract=contract)

    def v2(self, text):
        return self.run_contract(text, V2)

    def legacy(self, text):
        return self.run_contract(text, LEGACY)

    def nf(self, *bodies, n=None):
        """A no-fusion report whose candidates carry exactly the given bodies, numbered 1..n."""
        cands = "\n".join(f"CANDIDATE {i}: {body}" for i, body in enumerate(bodies, 1))
        return no_fusion_text(self.a, self.b, n or len(bodies), cands=cands)

    def three(self, third):
        """Three candidates: two plain single-line ones and the one under test, as candidate 3."""
        one = f"first mechanism, different; failed test(s): 2; property ids: {self.ids}"
        two = f"second mechanism, different; failed test(s): 3; property ids: {self.ids}"
        return self.nf(one, two, third)

    def body(self, mech="a clear mechanism", failed="2, 3", ids=None, d1="\n", d2="\n", ind="", b1="", b2=""):
        ids = self.ids if ids is None else ids
        return f"{mech}{d1}{ind}{b1}Failed test(s): {failed}{d2}{ind}{b2}Property ids: {ids}"

    def check(self, result, name):
        return next(c for c in result["checks"] if c["name"] == name)

    def assertValid(self, result):
        self.assertEqual(result["verdict"], VALID, result["failed_checks"])

    def assertMalformed(self, result, fault, n=3):
        self.assertEqual(result["verdict"], INVALID)
        well = self.check(result, "candidate_labels_well_formed")
        self.assertFalse(well["passed"])
        self.assertIn(f"candidate {n}: {fault}", well["detail"])
        for name in ("candidates_each_rejected", "candidate_property_ids_valid"):
            chk = self.check(result, name)
            self.assertFalse(chk["passed"])
            self.assertIn(f"candidate {n}: labels malformed, not evaluated", chk["detail"])
        self.assertIsNone(result["parsed"])


# --- criterion 3 and 16: selector, labelling, determinism ---------------------------------

class SelectorTests(ContractTestCase):
    def test_module_defines_exactly_the_three_contract_identifiers(self):
        import proposer.m2_validate as mod
        self.assertEqual(mod.CONTRACT_LEGACY, LEGACY)
        self.assertEqual(mod.CONTRACT_V2, V2)
        self.assertEqual(mod.CONTRACT_V3, "imp-001-text-v3")
        self.assertEqual(tuple(mod.CONTRACTS), (LEGACY, V2, "imp-001-text-v3"))

    def test_no_contract_argument_is_the_legacy_contract(self):
        for text in (self.nf(f"m; failed test(s): 2; property ids: {self.ids}"), proposal_text(self.a, self.b),
                     self.nf(self.body())):
            default = validate_output(text, self.a, self.b, "end_turn")
            self.assertEqual(default, self.legacy(text))
            self.assertNotIn("contract", default)

    def test_unknown_empty_and_none_contracts_raise_value_error_before_any_check(self):
        for bad in ("imp-001-text-v4", "", None, "IMP-001-M2", "imp-001-m2 ", 2):
            with self.subTest(contract=bad):
                with self.assertRaises(ValueError):
                    validate_output("OUTCOME: no-fusion", self.a, self.b, "end_turn", contract=bad)
                with self.assertRaises(ValueError):           # even for text that is not an output at all
                    validate_output("", self.a, self.b, None, contract=bad)

    def test_the_contract_is_keyword_only(self):
        param = inspect.signature(validate_output).parameters["contract"]
        self.assertEqual(param.kind, inspect.Parameter.KEYWORD_ONLY)
        self.assertEqual(param.default, LEGACY)
        with self.assertRaises(TypeError):
            validate_output("OUTCOME: no-fusion", self.a, self.b, "end_turn", V2)

    def test_only_a_successor_result_carries_the_contract_label(self):
        text = self.nf(f"m; failed test(s): 2; property ids: {self.ids}")
        self.assertEqual(self.v2(text)["contract"], V2)
        self.assertNotIn("contract", self.legacy(text))
        early = self.v2("not an output")                     # an early-return path is labelled too
        self.assertEqual(early["contract"], V2)
        self.assertNotIn("contract", self.legacy("not an output"))

    def test_the_same_input_validated_twice_gives_an_identical_result(self):
        texts = (self.nf(self.body()), self.nf(f"m; failed test(s): 2; property ids: {self.ids}"),
                 proposal_text(self.a, self.b), self.nf(self.body(d1="; ", d2="\n")))
        for text in texts:
            for contract in (LEGACY, V2):
                with self.subTest(contract=contract):
                    self.assertEqual(self.run_contract(text, contract), self.run_contract(text, contract))


# --- criterion 5, 6, 7, 8: the intended fix and what stays accepted -----------------------

class SuccessorCandidateTests(ContractTestCase):
    def m2_layout(self, i):
        return (f"Mechanism: candidate {i} reads the first ability; it then; with a semicolon inside,\n"
                f"hands the result to the second ability on a new line {i}.\n"
                "\n"
                f"Failed test(s): tests 2 and {i + 1}\n"
                f"Property ids: {self.ids}")

    def test_the_intended_fix_three_multiline_candidates_pass_under_the_successor_and_fail_under_legacy(self):
        text = self.nf(self.m2_layout(1), self.m2_layout(2), self.m2_layout(3))
        r = self.v2(text)
        self.assertValid(r)
        for name in CAND_CHECKS:
            self.assertTrue(self.check(r, name)["passed"], name)
        first = r["parsed"]["candidates"][0]
        self.assertEqual(first["mechanism"],
                         "candidate 1 reads the first ability; it then; with a semicolon inside,\n"
                         "hands the result to the second ability on a new line 1.")
        self.assertEqual(first["failed_tests"], "tests 2 and 2")
        self.assertEqual(first["property_ids"], [self.id_a, self.id_b])
        old = self.legacy(text)
        self.assertEqual(old["verdict"], INVALID)
        self.assertIn("candidates_each_rejected", old["failed_checks"])
        self.assertIn("candidate_property_ids_valid", old["failed_checks"])

    def test_the_original_single_line_semicolon_form_passes_both_contracts_with_the_same_parsed_fields(self):
        for n in (1, 3):
            text = no_fusion_text(self.a, self.b, n)
            old, new = self.legacy(text), self.v2(text)
            self.assertValid(old)
            self.assertValid(new)
            self.assertEqual(old["parsed"], new["parsed"])
        one = f"a mechanism; with an inner semicolon; failed test(s): 2, 3; property ids: {self.ids}"
        text = self.nf(one)
        self.assertEqual(self.legacy(text)["parsed"]["candidates"][0]["mechanism"], "a mechanism; with an inner semicolon")
        self.assertEqual(self.legacy(text)["parsed"], self.v2(text)["parsed"])

    def test_indentation_variants_pass(self):
        for ind in ("  ", "    ", "\t"):
            with self.subTest(indent=repr(ind)):
                r = self.v2(self.three(self.body(ind=ind)))
                self.assertValid(r)
                self.assertEqual(r["parsed"]["candidates"][2]["mechanism"], "a clear mechanism")
                self.assertEqual(r["parsed"]["candidates"][2]["failed_tests"], "2, 3")

    def test_bullet_variants_pass(self):
        for bullet in BULLETS:
            for ind in ("", "  "):
                with self.subTest(bullet=bullet, indent=repr(ind)):
                    r = self.v2(self.three(self.body(ind=ind, b1=bullet + " ", b2=bullet + " ")))
                    self.assertValid(r)
                    got = r["parsed"]["candidates"][2]
                    self.assertEqual((got["mechanism"], got["failed_tests"], got["property_ids"]),
                                     ("a clear mechanism", "2, 3", [self.id_a, self.id_b]))

    def test_label_case_variants_pass(self):
        for failed, ids in (("FAILED TEST(S):", "PROPERTY IDS:"), ("failed tests:", "property ids:"),
                            ("Failed Test:", "Property Ids:"), ("failed test(s):", "PrOpErTy iDs:")):
            with self.subTest(failed=failed):
                text = self.three(f"a clear mechanism\n{failed} 2, 3\n{ids} {self.ids}")
                self.assertValid(self.v2(text))

    def test_crlf_and_lf_line_endings_pass_and_are_equivalent(self):
        text = self.nf(self.m2_layout(1), self.m2_layout(2), self.m2_layout(3))
        lf, cr = self.v2(text), self.v2(crlf(text))
        self.assertValid(lf)
        self.assertValid(cr)
        self.assertEqual(lf["parsed"], cr["parsed"])
        for bullet in BULLETS:
            self.assertValid(self.v2(crlf(self.three(self.body(b1=bullet + " ", b2=bullet + " ")))))

    def test_a_leading_mechanism_label_is_stripped(self):
        r = self.v2(self.three("Mechanism: a clear mechanism\nFailed test(s): 2\nProperty ids: " + self.ids))
        self.assertValid(r)
        self.assertEqual(r["parsed"]["candidates"][2]["mechanism"], "a clear mechanism")

    def test_mixed_delimiters_first_label_semicolon_second_label_line_start(self):
        r = self.v2(self.three(self.body(d1="; ", d2="\n")))
        self.assertValid(r)
        got = r["parsed"]["candidates"][2]
        self.assertEqual((got["mechanism"], got["failed_tests"], got["property_ids"]),
                         ("a clear mechanism", "2, 3", [self.id_a, self.id_b]))
        self.assertValid(self.v2(crlf(self.three(self.body(d1=";\n", d2="\n", b2="- ")))))

    def test_mixed_delimiters_first_label_line_start_second_label_semicolon(self):
        r = self.v2(self.three(self.body(d1="\n", d2="; ")))
        self.assertValid(r)
        got = r["parsed"]["candidates"][2]
        self.assertEqual((got["mechanism"], got["failed_tests"], got["property_ids"]),
                         ("a clear mechanism", "2, 3", [self.id_a, self.id_b]))
        self.assertValid(self.v2(crlf(self.three(self.body(d1="\n", d2=";\n", b1="* ")))))


# --- criterion 9: malformed candidates, each with its specific detail ---------------------

class MalformedCandidateTests(ContractTestCase):
    def test_a_duplicate_label_is_rejected(self):
        self.assertMalformed(self.v2(self.three(f"m\nFailed test(s): 2\nFailed test(s): 3\nProperty ids: {self.ids}")),
                             "duplicate label: failed test(s)")
        self.assertMalformed(self.v2(self.three(f"m\nFailed test(s): 2\nProperty ids: {self.ids}\nProperty ids: {self.id_a}")),
                             "duplicate label: property ids")

    def test_a_case_variant_duplicate_label_is_rejected(self):
        text = self.three(f"m; Failed test(s): 2; failed TESTS: 3; property ids: {self.ids}")
        self.assertMalformed(self.v2(text), "duplicate label: failed test(s)")

    def test_a_label_quoted_inside_the_mechanism_prose_is_rejected(self):
        text = self.three(f"the report says failed tests: none here; Failed test(s): 2\nProperty ids: {self.ids}")
        self.assertMalformed(self.v2(text), "misplaced label: failed test(s)")
        text = self.three(f"it cites property ids: x in prose\nFailed test(s): 2\nProperty ids: {self.ids}")
        self.assertMalformed(self.v2(text), "misplaced label: property ids")

    def test_a_label_attached_to_a_word_is_rejected(self):
        text = self.three(f"m\nunfailed tests: 2\nProperty ids: {self.ids}")
        self.assertMalformed(self.v2(text), "misplaced label: failed test(s)")

    def test_a_bullet_after_a_semicolon_is_not_a_legal_position(self):
        text = self.three(f"m; - Failed test(s): 2\nProperty ids: {self.ids}")
        self.assertMalformed(self.v2(text), "misplaced label: failed test(s)")

    def test_a_missing_label_is_rejected(self):
        self.assertMalformed(self.v2(self.three("m; Failed test(s): 2")), "missing label: property ids")
        self.assertMalformed(self.v2(self.three(f"m\nProperty ids: {self.ids}")), "missing label: failed test(s)")

    def test_reversed_order_is_rejected(self):
        text = self.three(f"m\nProperty ids: {self.ids}\nFailed test(s): 2")
        self.assertMalformed(self.v2(text), "labels in reversed order")

    def test_an_empty_mechanism_is_rejected(self):
        for text in (self.three(f"Failed test(s): 2\nProperty ids: {self.ids}"),
                     self.three(f"Mechanism:\nFailed test(s): 2\nProperty ids: {self.ids}"),
                     self.three(f"Mechanism: \n   \nFailed test(s): 2\nProperty ids: {self.ids}")):
            self.assertMalformed(self.v2(text), "empty mechanism")

    def test_whitespace_only_failed_tests_and_property_ids_fields_are_rejected(self):
        self.assertMalformed(self.v2(self.three(f"m; Failed test(s):    ; Property ids: {self.ids}")),
                             "empty failed-tests field")
        self.assertMalformed(self.v2(self.three(f"m\nFailed test(s):\nProperty ids: {self.ids}")),
                             "empty failed-tests field")
        self.assertMalformed(self.v2(self.three("m\nFailed test(s): 2\nProperty ids:   ")), "empty property-ids field")
        self.assertMalformed(self.v2(self.three("m\nFailed test(s): 2\nProperty ids:\n")), "empty property-ids field")

    def test_a_malformed_candidate_does_not_stop_the_other_checks_from_running(self):
        r = self.v2(self.three("m; Failed test(s): 2"))
        self.assertTrue(self.check(r, "candidate_count_and_numbering")["passed"])
        self.assertTrue(self.check(r, "candidates_distinct")["passed"])


# --- criterion 10: structural separators never fill a field (Amendment A) ------------------

class SeparatorRemovalTests(ContractTestCase):
    def test_an_empty_mechanism_before_each_bullet_style_is_rejected(self):
        for bullet in BULLETS:
            for text in (f"{bullet} Failed test(s): 2\nProperty ids: {self.ids}",
                         f"Mechanism:\n{bullet} Failed test(s): 2\nProperty ids: {self.ids}",
                         f"  {bullet}   Failed test(s): 2\n  {bullet} Property ids: {self.ids}"):
                with self.subTest(bullet=bullet, text=text):
                    self.assertMalformed(self.v2(self.three(text)), "empty mechanism")
                    self.assertMalformed(self.v2(crlf(self.three(text))), "empty mechanism")

    def test_an_empty_failed_tests_field_before_each_bullet_style_is_rejected(self):
        for bullet in BULLETS:
            for text in (f"m\nFailed test(s):\n{bullet} Property ids: {self.ids}",
                         f"m; Failed test(s):\n  {bullet}   Property ids: {self.ids}",
                         f"m\n{bullet} Failed test(s):\n{bullet} Property ids: {self.ids}"):
                with self.subTest(bullet=bullet, text=text):
                    self.assertMalformed(self.v2(self.three(text)), "empty failed-tests field")
                    self.assertMalformed(self.v2(crlf(self.three(text))), "empty failed-tests field")

    def test_each_field_stays_empty_when_only_a_semicolon_indentation_or_a_line_break_separates_it(self):
        mech = {"semicolon": "; Failed test(s): 2; Property ids: {i}", "indentation": "   Failed test(s): 2\n   Property ids: {i}",
                "line break": "\nFailed test(s): 2\nProperty ids: {i}", "semicolon and break": ";\n  Failed test(s): 2\nProperty ids: {i}"}
        failed = {"semicolon": "m; Failed test(s): ; Property ids: {i}", "indentation": "m\nFailed test(s):\n    Property ids: {i}",
                  "line break": "m\nFailed test(s):\nProperty ids: {i}", "semicolon and break": "m\nFailed test(s): ;\n  Property ids: {i}"}
        for kind, template in mech.items():
            with self.subTest(field="mechanism", separator=kind):
                text = self.three(template.format(i=self.ids))
                self.assertMalformed(self.v2(text), "empty mechanism")
                self.assertMalformed(self.v2(crlf(text)), "empty mechanism")
        for kind, template in failed.items():
            with self.subTest(field="failed tests", separator=kind):
                text = self.three(template.format(i=self.ids))
                self.assertMalformed(self.v2(text), "empty failed-tests field")
                self.assertMalformed(self.v2(crlf(text)), "empty failed-tests field")

    def test_a_property_ids_field_made_only_of_separator_tokens_is_rejected(self):
        for tail in (";", " ; ;", "-", "*", DOT, "\n", "  \n - ;"):
            with self.subTest(tail=repr(tail)):
                self.assertMalformed(self.v2(self.three("m\nFailed test(s): 2\nProperty ids:" + tail)), "empty property-ids field")

    def test_real_content_that_contains_a_bullet_character_stays_content(self):
        r = self.v2(self.three(f"first line\n- a sub point\nsecond line\nFailed test(s): 2 -\n- Property ids: {self.ids}"))
        self.assertValid(r)
        got = r["parsed"]["candidates"][2]
        self.assertEqual(got["mechanism"], "first line\n- a sub point\nsecond line")
        self.assertEqual(got["failed_tests"], "2 -")
        r = self.v2(self.three(f"m\nFailed test(s): 2 * 3 {DOT} 4; Property ids: {self.ids}"))
        self.assertValid(r)
        self.assertEqual(r["parsed"]["candidates"][2]["failed_tests"], f"2 * 3 {DOT} 4")

    def test_only_the_separator_that_belongs_to_the_next_label_is_removed(self):
        r = self.v2(self.three(f"mech one;; \n  \n- Failed test(s): 2 ;\n  * Property ids: {self.ids}"))
        self.assertValid(r)
        got = r["parsed"]["candidates"][2]
        self.assertEqual((got["mechanism"], got["failed_tests"]), ("mech one", "2"))


# --- criterion 11: line boundaries are preserved (Amendment B), candidates -----------------

class LineBoundaryTests(ContractTestCase):
    def test_a_label_at_a_line_start_passes_under_lf_and_crlf(self):
        text = self.three(f"a clear mechanism\nFailed test(s): 2\nProperty ids: {self.ids}")
        self.assertValid(self.v2(text))
        self.assertValid(self.v2(crlf(text)))

    def test_the_same_text_with_the_line_break_replaced_by_a_space_is_rejected(self):
        text = self.three(f"a clear mechanism Failed test(s): 2\nProperty ids: {self.ids}")
        self.assertMalformed(self.v2(text), "misplaced label: failed test(s)")
        text = self.three(f"a clear mechanism\nFailed test(s): 2 Property ids: {self.ids}")
        self.assertMalformed(self.v2(text), "misplaced label: property ids")
        self.assertMalformed(self.v2(crlf(text)), "misplaced label: property ids")

    def test_a_line_break_inside_a_label_is_not_a_label(self):
        text = self.three(f"a clear mechanism\nFailed\ntests: 2\nProperty ids: {self.ids}")
        self.assertMalformed(self.v2(text), "missing label: failed test(s)")

    def test_a_line_break_inside_the_mechanism_survives_and_crlf_is_normalized(self):
        text = self.three(f"line one; with semicolon\r\nline two\r\n\r\nline four\r\nFailed test(s): 2\r\nProperty ids: {self.ids}")
        r = self.v2(text)
        self.assertValid(r)
        self.assertEqual(r["parsed"]["candidates"][2]["mechanism"], "line one; with semicolon\nline two\n\nline four")

    def test_an_injected_candidate_boundary_is_isolated_and_not_merged(self):
        text = self.nf(self.body(), "second mechanism, different\nCANDIDATE 7: smuggled, different\n" + self.body(),
                       f"third mechanism, different; failed test(s): 2; property ids: {self.ids}")
        r = self.v2(text)
        self.assertEqual(r["verdict"], INVALID)
        self.assertFalse(self.check(r, "candidate_count_and_numbering")["passed"])
        self.assertIsNone(r["parsed"])

    def test_an_unknown_property_id_and_bad_numbering_are_still_rejected(self):
        unknown = f"{self.a.slug}.not_a_property"
        bad_id = self.v2(self.three(self.body(ids=f"{self.id_a}, {unknown}")))
        self.assertEqual(bad_id["verdict"], INVALID)
        self.assertTrue(self.check(bad_id, "candidate_labels_well_formed")["passed"])
        self.assertFalse(self.check(bad_id, "candidate_property_ids_valid")["passed"])
        self.assertIn(unknown, self.check(bad_id, "candidate_property_ids_valid")["detail"])
        cands = "\n".join(f"CANDIDATE {i}: {self.body(mech=f'mechanism {i} is different')}" for i in (1, 3))
        skipped = self.v2(no_fusion_text(self.a, self.b, 2, cands=cands))
        self.assertEqual(skipped["verdict"], INVALID)
        self.assertFalse(self.check(skipped, "candidate_count_and_numbering")["passed"])


# --- criterion 14: the levels grammar (Amendment B) ----------------------------------------

LEVEL_ROWS = (
    # (label, section text after the marker, accepted by v2, accepted by legacy)
    ("semicolon", "shared structure 3; emergence 2", True, True),
    ("comma", "shared structure 3, emergence 2", True, False),
    ("line break", "shared structure 3\nemergence 2", True, False),
    ("spaces around a semicolon", "shared structure 3 ;   emergence 2", True, True),
    ("tabs around a comma", "shared structure 3\t,\temergence 2", True, False),
    ("spaces and tabs around a line break", "shared structure 3 \t\n \t emergence 2", True, False),
    ("case", "SHARED Structure 3; EMERGENCE 2", True, True),
    ("one trailing period", "shared structure 3; emergence 2.", True, True),
    ("no separator", "shared structure 3 emergence 2", False, False),
    ("doubled comma", "shared structure 3,, emergence 2", False, False),
    ("doubled semicolon", "shared structure 3;; emergence 2", False, False),
    ("semicolon then line break", "shared structure 3;\nemergence 2", False, True),
    ("comma then line break", "shared structure 3,\nemergence 2", False, False),
    ("reversed", "emergence 2; shared structure 3", False, False),
    ("duplicate declaration", "shared structure 3; emergence 2; shared structure 3; emergence 2", False, True),
    ("duplicate on two lines", "shared structure 3; emergence 2\nshared structure 3; emergence 2", False, True),
    ("two line breaks", "shared structure 3\n\nemergence 2", False, False),
    ("a line of only spaces between", "shared structure 3\n \t\nemergence 2", False, False),
    ("form feed around the separator", "shared structure 3" + FF + ";" + FF + "emergence 2", False, True),
    ("no-break space around the separator", "shared structure 3" + NBSP + "; emergence 2", False, True),
    ("line break between the words", "shared\nstructure 3; emergence 2", False, True),
    ("other text after", "shared structure 3; emergence 2 (high)", False, True),
    ("other text before", "levels: shared structure 3; emergence 2", False, True),
    ("a space before the period", "shared structure 3; emergence 2 .", False, True),
    ("shared structure 4", "shared structure 4; emergence 2", False, False),
    ("shared structure 0", "shared structure 0; emergence 2", False, False),
    ("emergence 1", "shared structure 3; emergence 1", False, False),
    ("emergence 4", "shared structure 3; emergence 4", False, False),
)


class LevelsTests(ContractTestCase):
    def levels_text(self, section):
        return proposal_text(self.a, self.b, levels="DECLARED LEVELS: " + section)

    def accepted(self, result):
        return self.check(result, "declared_levels_present")["passed"]

    def test_the_levels_table_under_the_successor_and_pinned_under_legacy(self):
        for label, section, want_v2, want_legacy in LEVEL_ROWS:
            for ending in ("lf", "crlf"):
                with self.subTest(row=label, endings=ending):
                    text = self.levels_text(section)
                    text = crlf(text) if ending == "crlf" else text
                    new, old = self.v2(text), self.legacy(text)
                    self.assertEqual(self.accepted(new), want_v2, new["checks"])
                    self.assertEqual(self.accepted(old), want_legacy, old["checks"])
                    if want_v2:
                        self.assertValid(new)
                        self.assertEqual(new["parsed"]["declared_levels"], {"shared_structure": 3, "emergence": 2})

    def test_duplicate_levels_headings_fail_template_structure_under_both_contracts_and_nothing_is_parsed(self):
        text = self.levels_text("shared structure 3; emergence 2\nDECLARED LEVELS: shared structure 2; emergence 3")
        new, old = self.v2(text), self.legacy(text)
        for result in (new, old):
            self.assertEqual(result["verdict"], INVALID)
            self.assertFalse(self.check(result, "template_structure")["passed"])
            self.assertEqual([c["name"] for c in result["checks"]].count("declared_levels_present"), 0)
            self.assertIsNone(result["parsed"])
        self.assertEqual({k: v for k, v in new.items() if k != "contract"}, old)

    def test_a_divider_line_between_the_two_parts_is_dropped_by_shared_extraction_and_pinned(self):
        # Disclosed in AUTH-020: _sections drops any line that begins with '---' before the levels
        # grammar sees the text, so the two parts below are judged as separated by one line break.
        for divider in ("---", "--- note", "   ---"):
            with self.subTest(divider=divider):
                text = self.levels_text(f"shared structure 3\n{divider}\nemergence 2")
                new, old = self.v2(text), self.legacy(text)
                self.assertTrue(self.accepted(new))
                self.assertEqual(new["parsed"]["declared_levels"], {"shared_structure": 3, "emergence": 2})
                self.assertFalse(self.accepted(old))
        two = self.levels_text("shared structure 3\n---\n\nemergence 2")
        self.assertFalse(self.accepted(self.v2(two)))        # a real blank line is still a second break


# --- criterion 15: the limitation grammar is unchanged (R5) ---------------------------------

def proposal_text_entries(text):
    """The limitation entries the module's own pattern reads from a text (parsed is None once a result is INVALID)."""
    block = text.split("LIMITATION SOURCES:\n", 1)[1].split("\nDISCLOSED UNCERTAINTIES", 1)[0]
    return [{"limitation": m.group("lim"), "source": m.group("src")} for m in map(_LIMITATION_RE.match, block.split("\n")) if m]


class LimitationCharacterizationTests(ContractTestCase):
    LIM = "Works only where both conditions hold at once."

    def sources(self, block):
        return proposal_text(self.a, self.b, lims="LIMITATION SOURCES:\n" + block)

    def both(self, text):
        """Run both contracts. Everything is identical except the label and the DECLARED LEVELS grammar's wording."""
        old, new = self.legacy(text), self.v2(text)
        same = {k: v for k, v in new.items() if k != "contract"}
        for result in (same, old):
            result["checks"] = [dict(c, detail="") if c["name"] == "declared_levels_present" else c for c in result["checks"]]
        self.assertEqual(same, old)
        return old

    def test_one_limitation_to_source_per_line_matches(self):
        r = self.both(self.sources(f"  {self.LIM} -> {self.id_a}"))
        self.assertValid(r)
        self.assertEqual(r["parsed"]["limitation_sources"], [{"limitation": self.LIM, "source": self.id_a}])

    def test_a_bulleted_line_matches_under_both_contracts(self):
        for bullet in BULLETS:
            r = self.both(self.sources(f"{bullet} {self.LIM} -> {self.id_a}"))
            self.assertValid(r)

    def test_a_wrapped_limitation_does_not_match(self):
        text = self.sources(f"  Works only where both\n  conditions at once -> {self.id_a}")
        r = self.both(text)
        self.assertEqual(r["verdict"], INVALID)
        self.assertFalse(self.check(r, "limitations_sourced")["passed"])
        self.assertEqual([e["limitation"] for e in proposal_text_entries(text)], ["conditions at once"])

    def test_a_line_with_no_arrow_contributes_no_entry(self):
        text = self.sources(f"  a stray note without an arrow\n  {self.LIM} -> {self.id_a}")
        r = self.both(text)
        self.assertValid(r)
        self.assertEqual(len(r["parsed"]["limitation_sources"]), 1)
        none = self.both(self.sources(f"  {self.LIM}"))
        self.assertFalse(self.check(none, "limitations_sourced")["passed"])


if __name__ == "__main__":
    unittest.main()
