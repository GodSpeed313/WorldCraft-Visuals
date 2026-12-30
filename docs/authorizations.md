# Authorizations

This file records operator authorizations to edit corpus text. It exists because an authorization
that lives only in a chat turn, a commit message, or a signature row is not discoverable later by
anyone reading the corpus.

**What this file is not.** It is not a section or appendix of any contract or ruling. It is not the
gap register (`open_contract_gaps.md`), which tracks what a contract fails to enforce, and it is not
the corrections register (`corrections.md`), which records defects in text and — by its own standing
rule at `corrections.md:12-13` — **cannot** authorize an edit. An authorization is a third act: it
grants permission to change text, names exactly what may change, and closes when the authorized
commit lands.

**Standing rule.** An entry here authorizes only what it names. Nothing in this file is a signature,
and no entry ticks a sign-off box. An authorization that has been exercised remains on the record;
it is not deleted once used.

**Why this file was created on 2026-08-23.** The two prior pre-signature amendments to Contract 001
were authorized nowhere in the corpus. `425aa09` (`:114`, `:153`) carries its authority only in its
commit message — *"Operator ruling: match :114 to :128's count basis rather than tie it to a support
threshold."* `0c83577` (`:57`) carries no authorization line at all, and is known to have been
authorized only because §6's signature (`contract_001_domain_resolution.md:271`) later cites it as
*"the standing precedent that the route is available in this corpus."* Grepping `docs/` for either
hash returns two signature rows and nothing else. Those two amendments are not reopened by this
file; the gap in the record is noted, not retroactively filled.

---

## AUTH-001

```
Authorizes:        editing Contract 001 §7, and only §7
Target lines:      :245, :246, :248 — three edits, enumerated below
Route:             amend-then-sign (route A), per the precedent at 0c83577
Granted by:        Kevin Brown, operator
Granted at:        2026-08-23, in session
Basis:             CR-002 findings 1, 2, 3 and CR-003, all recorded in
                   corrections.md; §7 is UNSIGNED, so no attestation is
                   disturbed by an edit made before signature
Status:            granted; NOT YET EXERCISED — no edit has been made to
                   contract_001_domain_resolution.md as of this recording
```

**Why route A and not route C.** Route C — relocating §7 out of the contract entirely, so that
§1's self-test (`contract_001_domain_resolution.md:41-42`) no longer reaches it — was presented and
not taken. Route A keeps `:239`'s pattern where a reader of the contract meets it, and §6's own
stated test for when amendment is available is met: these are local text repairs, not the
*"substantive invariant design with implementation consequences"* that §6's signature
(`contract_001_domain_resolution.md:271`) gives as its reason for declining the route for GAP-4 and
GAP-5. No invariant is touched by any edit below.

### The three authorized edits

**Edit 1 — `:245`, row 2's "what is preserved" cell.** Discharges CR-002 finding 1.

- From: `the meaning of a category`
- To: `the integrity of what members inherit from a family`

Grounded in `ruling_002_family_taxonomy_integrity.md:96` and the mechanism amendment at
`ruling_002_family_taxonomy_integrity.md:101-108`. Deliberately neutral between the two inheritance
channels: the amendment warns at `ruling_002_family_taxonomy_integrity.md:107-108` that a future
reader must not read the grounding sentence as current behavior, so the cell may not say
"grounding"; "classification" alone would drop the prospective half the amendment states is a
reason for the same rule.

**Edit 2 — `:246`, row 3's rule cell.** Discharges CR-002 finding 2.

- From: `ambiguity is preserved, never collapsed`
- To: `ambiguity is preserved, never collapsed; selecting arbitrarily is prohibited`

I3 (`contract_001_domain_resolution.md:221-222`) closes *"Selecting arbitrarily is prohibited"* —
the clause §6's signature (`:271`) identifies as operative and without which it holds I3 is not
adequately represented. Row 3's "what is preserved" cell was not flagged by Beat 1 and is **not**
authorized for change.

**Edit 3 — `:248`, the synthesis sentence.** Discharges CR-002 finding 3 **and** CR-003 in a single
amendment.

- From: `In each case the system is permitted to be *incomplete* but never permitted to be *falsely certain*.`
- To: `Each of the three rules accepts a less resolved result rather than a wrongly resolved one: a duplicate left unmerged, a family left unadmitted, a domain left unselected.`

**One edit, not two, and the reason is not merely that both defects share a sentence.** A bare
strike of *"in each case"* would repair jurisdiction — the distribution onto row 2 disappears and
the subject reverts to I6's shape — but would leave *"the system is permitted to be incomplete"*
asserted without restriction and without any cited support, which is a worse sourcing posture than
CR-002 finding 3 describes rather than a repair of it. Each defect's fix redefines the other's
target, so the two cannot be sequenced in either order and must be one amendment justified by both
findings.

The replacement was checked against four things:

1. **Jurisdiction (CR-003).** The subject is *the three rules*, not *the system*, and no deontic
   verb remains. The sentence reports rather than conditions, placing it in the same observational
   register as `:245`, which already survives `:41-42`.
2. **`:239`'s stated purpose.** The section's value is the pattern. The replacement names all three
   rows in table order, so the sentence stays tied to the table it summarizes.
3. **CR-002 finding 3.** The original's error was choosing *incomplete* as the unifying term, which
   fits rows 2-3 but not row 1, where Ruling 001 §1 licenses noise — over-completeness
   (`ruling_001_canonicalization_policy.md:31`). *Less resolved* covers all three: an unmerged
   duplicate is an identity question the system declined to decide. Row 1 is no longer an exception.
4. **What Beat 1 found sound is preserved.** *"Never falsely certain"* held across all three rows;
   *"rather than a wrongly resolved one"* carries it forward.

### This authorization does NOT authorize

- Any edit to `contract_001_domain_resolution.md` outside `:245`, `:246`, and `:248`.
- Any wording at those three lines other than the wording set out above. A different repair requires
  a different authorization.
- Ticking §7's sign-off box (`:272`), or any other box. Amendment and signature are separate acts,
  and §7 remains unsigned when the authorized edits land.
- Any edit to `:272`'s existing text, whose rejection as clearance is recorded in CR-003.
- Reopening, amending, or correcting CR-002 or CR-003, or any signed row.
- Any edit to Ruling 001 or Ruling 002, both LOCKED.
- Route C. Relocating §7 out of the contract is not authorized by this entry.

### Verification required before the authorized commit lands

- Every line of `contract_001_domain_resolution.md` other than `:245`, `:246`, and `:248` byte-identical
  to the pre-edit file, so no signature's anchors shift — the check `0c83577`'s commit message
  records ("zero anchor shift").
- File length unchanged at 275 lines.
- Every `:NNN` reference in the amended §7 re-resolved by extraction against the post-edit file.

### Known consequence, recorded not addressed

CR-002 and CR-003 quote `:245`, `:246`, and `:248` as they read **before** these edits. Those
quotations become historical on the authorized commit. Both entries are true as of their recording
dates and are left as recorded, per the standing disposition this corpus applies to signatures.
Correcting them would be a separate act, and this authorization does not permit it.

**Acknowledgment** — an acknowledgment, not a section signature.

```
Acknowledged (operator): Kevin Brown
Acknowledged at: 2026-08-23 19:20 EDT
```

Statement: *"AUTH-001 is acknowledged. Creating a third instrument rather than forcing the
authorization into `corrections.md` is correct, and it was checked into existence rather than
argued into it: grepping for the two prior amendment hashes and finding nothing outside a commit
message and two signature rows demonstrates that authorization living only in ephemeral text is
not a hypothetical risk — it has already happened twice. Recording that `425aa09` and `0c83577`
lack discoverable authorization, without retroactively supplying one, is right; the record should
show the gap existed rather than paper over it now that the fix is available. The authorization is
bounded to wording and not only to line numbers, and the does-not-authorize list is part of what is
granted, not commentary on it. **AUTH-001 pre-clears the permission question only. It does not
pre-clear the wording.** The §7 amendment commit remains subject to diff review of its proposed
replacement text before it lands; permission and wording-is-good are separate reviews, even though
this entry lists specimens."*

---

## AUTH-002

```
Authorizes:        adding authored new text to Contract 001 §8, and only §8
Target lines:      insertion after :259 and before :261 — :250 through :259
                   byte-identical, the normative clause at :252-254 not altered
Route:             extend-then-close-then-sign — three acts, not two, per
                   open_contract_gaps.md:397-403
Granted by:        Kevin Brown, operator
Granted at:        2026-08-25, in session
Basis:             GAP-8 (open_contract_gaps.md:313-405), whose closure
                   condition at open_contract_gaps.md:380-388 requires
                   authored new text; §8 is UNSIGNED at :273, so no
                   attestation is disturbed by an edit made before signature
Status:            granted; NOT YET EXERCISED — no edit has been made to
                   contract_001_domain_resolution.md as of this recording
```

**Why this authorization is bounded differently from AUTH-001.** Two differences, both forced by what
GAP-8 asks for rather than chosen.

1. **No From/To specimens.** AUTH-001 bounded wording by specimen because each of its three edits
   replaced text that already existed. GAP-8 requires *"authored new text, not a wording
   substitution"* (`open_contract_gaps.md:394`); there is no From to quote. This entry therefore
   bounds by location and by required and forbidden content. That is a **weaker bound than
   AUTH-001's**, and it is stated as weaker rather than dressed up as equivalent; the
   does-not-authorize list below and the mandatory wording review are what compensate. The principle
   relied on is already on the record — AUTH-001's acknowledgment holds that *"permission and
   wording-is-good are separate reviews, even though this entry lists specimens"*
   (`authorizations.md:146-149`), and GAP-8 states the same requirement for this gap specifically
   (`open_contract_gaps.md:401-402`).
2. **Anchor shift is unavoidable.** AUTH-001 required every unedited line byte-identical *"so no
   signature's anchors shift"* and the file unchanged at 275 lines (`authorizations.md:118-121`). New
   text can satisfy neither. This is not a relaxation of AUTH-001's standard for convenience; it is a
   property of adding lines. It is governed by rule under **Known consequence** below.

### What the authorized text must do

Restated from GAP-8's closure condition (`open_contract_gaps.md:380-388`), because an authorization
that does not state what it is buying cannot be checked against what lands:

1. **Classify the requirement at `:252-254`** — mirroring what `:46-48` does for §2, or naming it a
   fourth kind of thing.
2. **Carry a scope statement** — stating what the requirement binds and what a signature on it
   attests.
3. **Be testable, or say why not** — an operational check in V1's form (`:87-90`), including what
   violating it looks like; or an explicit statement that no such test exists and why, in the manner
   of Ruling 001 §7.4's recorded deferral.

**Partial satisfaction does not close GAP-8** (`open_contract_gaps.md:390`). This authorization does
not permit a partial landing to be treated as closure, and landing text under it is not itself
closure.

### Why the own-scope-clause branch, and not an amended `:50`

GAP-8 offers both routes (`open_contract_gaps.md:384-385`). This entry authorizes only the second.

AUTH-001's basis line states the ground: an edit made before signature disturbs no attestation
(`authorizations.md:38-39`). `:50` has no such standing. It sits in §2, and §2's two rows are
**signed** at `:266` and `:267`; both signatures attest that the document satisfies conditions `:50`
scopes. This corpus has no precedent for amending text a signature attests, and establishing one is
not a side effect this authorization should carry while its actual subject is elsewhere.

**Consequence for the classification, stated because it is not obvious.** Because `:50` may not be
amended, the authorized text **may not classify `:252-254` as a third validity constraint.** `:50`
names V1 and V2 only. A V3 that `:50` does not reach would reproduce GAP-8's own finding — a
normative requirement no scope clause governs — in a new place and under a more official-looking
name. GAP-8 already says the clause *"is not a third validity constraint"* and that no V3 exists
anywhere in `docs/` (`open_contract_gaps.md:334-336`). The classification must therefore mirror
`:46-48`'s form for §8 alone, or name a fourth kind of thing per `open_contract_gaps.md:383`, and
carry its own scope statement either way.

### The `knowledge conditions` question — one branch only

GAP-8 records that §8's proviso restates V2's substance in V2's own coined term without citing V2,
the term occurring exactly twice in the contract, at `:96` and `:253`, and that closure must decide
whether this is *"duplication to remove, a cross-reference to add, or correct as written"*
(`open_contract_gaps.md:346-348`).

**This authorization permits the cross-reference branch only, and only inside the new text.** A
citation of V2 placed in the authorized text decides the question without touching `:252-254`.
Removing the duplication would mean rewriting the normative clause itself, which is not authorized
here; if that is the decision, it requires a different authorization. Concluding *correct as written*
requires no edit and is not restricted by this entry.

### This authorization does NOT authorize

- Any edit to `contract_001_domain_resolution.md` outside the insertion region after `:259` and
  before `:261`.
- Any alteration to `:250` through `:259`, including the normative clause at `:252-254` and the
  rationale at `:256-259`.
- Amending `:50`, any other text in §2, or any text attested by a signature at `:265` through `:272`.
- Classifying `:252-254` as V3, or as any member of the V-set, for the reason stated above.
- Adding an invariant, or creating I8. GAP-8 holds that an invariant is *"probably the wrong
  instrument"* (`open_contract_gaps.md:317-318`) and that I8 *"would create an eighth member of a set
  §8's clause does not belong to, without saying what the clause itself is"*
  (`open_contract_gaps.md:375-377`).
- Ticking §8's sign-off box at `:273`, or any other box. Extension and signature are separate acts,
  and §8 remains unsigned when the authorized text lands.
- Closing GAP-8 in the register. The register is a working ledger that rules nothing
  (`open_contract_gaps.md:3`) and closes this entry on the commit (`open_contract_gaps.md:403`);
  recording that closure is a separate act under the register's own rules, and it would be the
  register's **first** — its Closed section reads *"(none yet)"*
  (`open_contract_gaps.md:409-411`).
- Correcting any anchor that shifts as a result of the authorized commit. See **Known consequence**.
- Amending AUTH-001 to name CR-004, or repairing CR-004. CR-005 leaves both undecided
  (`corrections.md:559-560`); this entry decides neither and inherits neither.
- Reopening, amending, or correcting CR-002, CR-003, CR-004, CR-005, or any signed row.
- Any edit to Ruling 001 or Ruling 002, both LOCKED.

### Verification required before the authorized commit lands

- Lines `:1` through `:259` byte-identical to the pre-edit file.
- Every line from old `:260` to old `:275` byte-identical in **content**, its number larger by
  exactly N, where N is the count of lines added and is stated in the commit message.
- File length exactly 275 + N. The pre-edit file is 275 lines and contains zero CR bytes; both
  verified at granting, the latter by byte count rather than by line-oriented search.
- §8's box still reads `- [ ]`, at old `:273` / new `:273 + N`.
- Every `:NNN` in the new text extracted programmatically and re-resolved against the **post-edit**
  file, printing the line **content**, not merely checking the range (`audit_method.md:26-34`,
  `audit_method.md:55-61`, `audit_method.md:70-77`).
- Every cross-document anchor in the new text qualified with its filename, and **every item** in any
  list of anchors qualified, not only the first (`audit_method.md:46-53`, `audit_method.md:88-95`).
- Operator wording review of the drafted text, by diff, before it lands
  (`open_contract_gaps.md:401-402`).
- After push, the **remote** ref queried rather than the local branch (`audit_method.md:63-68`).

### Known consequence, stated as a rule

CR-005 found AUTH-001's known-consequence clause named two entries where three qualified, and left to
AUTH-002 onward *"whether future authorizations should state their known-consequence scope by rule
rather than by enumeration"* (`corrections.md:561-562`). This clause states a rule.

**Rule.** Every reference anywhere in this corpus to a line of `contract_001_domain_resolution.md` at
or after old `:260` — written qualified or bare, listed below or not, existing at this granting or
added before the commit — points after the authorized commit at a line number larger by exactly N.
Every such reference is true as of its recording date and is left as recorded. **This authorization
permits the correction of none of them.**

The disposition is the corpus's established one and the precedent is already on the record: `:269`
records that a Ruling 002 pointer had gone stale, *"now landing at"* a different line, and leaves it
*"recorded, not corrected, per the standing disposition that a signature is true as of its date."*
`:268` declines on the same ground to update `:266` and `:267` after the questions they routed had
been answered.

**Orientation only, and expressly not the operative enumeration.** At granting, extraction finds 29
such references across four files — `authorizations.md`, `contract_001_domain_resolution.md`,
`corrections.md` and `open_contract_gaps.md` — concentrated in the sign-off rows at `:265` through
`:273`. The rule above governs whether that count is complete and whether it goes stale. That is the
point of stating it as a rule: CR-005's defect was an enumeration accurate when written and
incomplete when exercised, and a count cannot fail that way if nothing depends on it.

**Acknowledgment** — an acknowledgment, not a section signature.

```
Acknowledged (operator): Kevin Brown
Acknowledged at: 2026-08-25 15:32 EDT
```

Statement: *"I acknowledge AUTH-002 as drafted — all four decisions as you made them
(own-scope-clause not amended `:50`, no V3, insertion after `:259`, cross-reference-only for
"knowledge conditions")."*

---

## AUTH-003

```
Authorizes:        an independent operator determination narrowly releasing
                   FE Requirements §39's "Existing WorldCraft-Visuals code —
                   UNMODIFIED" hold, for Seam 1 conformance work only
Target functions:  modality_classifier.py::classify()
                   modality_classifier.py::classify_fusion()
                   mythos_sync.py::build_legacy_profile()
Target tests:      test_engine.py::test_unknown_character_defaults_to_grounded
                   test_engine.py::test_unknown_characters_still_produce_a_valid_profile
Route:             operator determination (independent act, releasing the
                   hold) → recorded here for durability/discoverability →
                   implement → verify against the checklist below → commit
Granted by:        Kevin Brown, operator
Granted at:        2026-09-14, in session
Basis:             Ruling 001 §4 (`ruling_001_canonicalization_policy.md:153-218`),
                   LOCKED, ruling "resolve-then-proceed, never silently
                   default"; Ruling 001 §6 (`:276-322`), Normalization
                   Regression Case 001, naming "Unknown character/power
                   silently became GROUNDED" as failure #1 under Invariant 1;
                   ADR-001 Seam 1 (`adr_001_....md:70-76`), finding "no new
                   semantic ruling is required to prohibit unknown→GROUNDED;
                   only the concrete implementation path and scoped
                   authorization remain open"; FE Requirements §39, whose
                   hold is released ONLY for the scope named above
Status:            granted; NOT YET EXERCISED — no edit has been made to
                   any file as of this recording
```

**What actually releases the hold, and what this entry is.** These are two different things and this
entry keeps them separate on purpose:

- **The operator determination** is Kevin Brown's own act, made independently of this file, narrowing
  the FE §39 hold to permit exactly the work named above. That determination is what has legal force.
  It does not derive its authority from `authorizations.md`.
- **This AUTH-003 record** is the archive of that determination — the durable, discoverable place
  where the corpus states that the determination was made, what it covers, and what it does not. It
  performs the same function this register already performs for prior operator acts. It does not
  create the authority; it preserves it.

**On `authorizations.md`'s own stated scope — recorded explicitly, not glossed over:**

1. `authorizations.md`'s introductory text presently describes itself as recording authorizations "to
   edit corpus text." Read strictly, that sentence does not mention source code.
2. This entry does **not** determine that the register's stated subject matter generally encompasses
   source code. No such general finding is made here.
3. This entry does **not** expand or amend the register's introductory definition. That sentence is
   untouched by this entry, and this entry does not depend on it being read broadly.
4. The FE §39 hold release, for the narrow scope named above, is an **independent operator act** —
   its authority comes from Kevin Brown's own determination, not from this register's jurisdiction.
5. AUTH-003 exists to **record** that act, in the same durable/discoverable form every prior
   authorization uses, so it is not lost to a chat turn or an unlabeled commit message
   (`authorizations.md:3-5`, restating why this file exists at all).
6. Whether future code authorizations generally belong in this register, and under what definitional
   revision, is **not decided here** and remains open.
7. **AUTH-003's validity does not depend on resolving that broader question.** If the register's
   scope is later formally extended to code, or if code authorizations are later routed to some other
   instrument instead, this entry's validity is unaffected either way — it stands on the operator
   determination it records, not on a jurisdictional reading of this file's own definition.

### What "resolve-then-proceed" must do here, stated behaviorally

Restated so the authorized work has something to be checked against, not invented at implementation
time. Corrected against Ruling 001 §4's actual text rather than a shorthand attribution:

1. Unknown/unregistered character input passed to `classify()` must no longer silently become
   `GROUNDED`. Per §4's own diagram (`:160-172`), unrecognized input must instead follow the
   `normalization request` branch to either a resolved-and-validated result or an `unresolved →
   blocked` outcome — not default straight to a fabricated profile.
2. `classify_fusion()` must safely propagate or handle that outcome rather than failing through, or
   silently succeeding past, its modality-rank lookup (`MODALITY_RANK[...]` keyed off a fabricated
   modality would either `KeyError` or silently succeed today; neither is acceptable).
3. `build_legacy_profile()` must stop, or propagate, that outcome before it reaches downstream
   grounding/audit logic (`audit_power`/`ground_power`, untouched by this authorization, must not be
   reached with fabricated input as a result of this change).
4. The two named tests must be changed to assert the corrected Ruling-001 behavior for unrecognized
   input, rather than the superseded assertion that it yields `GROUNDED`.
5. No new unresolved-state semantics may be invented under this authorization. Ruling 001 §4 presents
   the four-state output framework (ADMITTED/SURFACED/CAUTIONARY/BLOCKED) at `:175-182`, but the table
   itself attributes SURFACED's governance to Ruling 002 §5.3, not to Ruling 001 alone. For
   unrecognized-character input specifically, §4's own diagram routes only to `CAUTIONARY` (pending,
   normalization requested) or `BLOCKED` (resolution/validation failed) — `ADMITTED` and `SURFACED`
   describe post-recognition or post-grounding outcomes and are not what `classify()` is expected to
   produce here. Implementation must map onto `CAUTIONARY`/`BLOCKED` as already defined; it must not
   invent a new state, and must not silently reach for `SURFACED`, which is Ruling 002's terminal
   grounding-layer concept, not a character-recognition outcome.

### This authorization does NOT authorize

- Any edit to `logic_auditor.py`. It must remain byte-identical.
- Either GAP-4 fallback site (`logic_auditor.py:136`, `:173-174`) or any GAP-4 resolution.
- Any Fusion Engine C1–C6 implementation.
- Anything concerning §10.3 / Seam 3, resolved as non-blocking by CR-007 but not otherwise touched.
- Anything concerning GAP-5.
- Any edit to `server.py`.
- Any dashboard/UI work, including `export_for_web` or `dashboard.html`.
- Any unrelated cleanup or refactoring in any file this authorization touches or elsewhere.
- Any change outside the three named production functions and two named tests.
- General release of the §39 existing-code UNMODIFIED hold. The hold remains in force for every file
  and function not named above, including the rest of `modality_classifier.py` and `mythos_sync.py`.
- Release of the successor-contract hold.
- Any amendment to `authorizations.md`'s introductory definition of what this register covers.

### Known residual limitation — recorded, not corrected, not legitimized

`server.py` calls `build_legacy_profile()` directly (`server.py:48`) and has no handling today for an
unresolved outcome distinct from a completed profile. Its current generic-error / non-render behavior
when something goes wrong upstream is **outside this authorization**. This authorization does not
correct that behavior and does not legitimize it as the intended handling of Ruling 001's
`CAUTIONARY`/`BLOCKED` states reaching an HTTP boundary. Encountering this limitation during
implementation is not grounds to expand this authorization's scope to `server.py`; that would require
a separate authorization.

### Verification required before any commit under this authorization lands

- Diff touches only: `modality_classifier.py::classify()`, `modality_classifier.py::classify_fusion()`,
  `mythos_sync.py::build_legacy_profile()`, `test_engine.py::test_unknown_character_defaults_to_grounded`,
  `test_engine.py::test_unknown_characters_still_produce_a_valid_profile`.
- `logic_auditor.py` byte-identical to its pre-commit state (`git diff --stat` empty for that path).
- No Fusion Engine C1–C6 component is introduced anywhere in the diff.
- Full existing test suite (`test_engine.py`, `test_hypothesis_properties.py`) is run, not only the
  two named tests.
- Every test failure, if any, beyond the two intentionally-changed tests is accounted for by name.
- No unrelated refactor or cleanup accompanies the change, in the touched files or elsewhere.

**Acknowledgment** — records Kevin Brown's own determination, in his own words.

```
Acknowledged (operator): Kevin Brown
Acknowledged at: 2026-09-14 00:11 EDT
```

Statement: *"I independently authorize the narrow release of the Fusion Engine Requirements §39
'Existing WorldCraft-Visuals code — UNMODIFIED' hold for Seam 1 conformance work only.

This release permits changes only to `modality_classifier.py::classify()`,
`modality_classifier.py::classify_fusion()`, and `mythos_sync.py::build_legacy_profile()`, together
with the corresponding updates to `test_engine.py::test_unknown_character_defaults_to_grounded` and
`test_engine.py::test_unknown_characters_still_produce_a_valid_profile`, for the purpose of
implementing Ruling 001 §4's already-established resolve-then-proceed model and eliminating the
silent unknown/unregistered-character → GROUNDED behavior.

I am exercising this authority independently of `authorizations.md`'s stated scope. I am not
determining that its definition generally encompasses source code, and I am not amending that
definition. AUTH-003 records this operator determination for durability and discoverability; it does
not supply the authority for it.

This authorization does not extend to `logic_auditor.py`, either GAP-4 fallback site, GAP-4
resolution, Fusion Engine C1–C6 implementation, §10.3 / Seam 3, GAP-5, `server.py`, dashboard/UI
work, unrelated cleanup or refactoring, or any other code or test outside the specifically named
scope. The remainder of the §39 existing-code UNMODIFIED hold remains in force, and the
successor-contract hold remains intact.

This authorization does not itself declare Seam 1 implemented or verified. The authorized
implementation must still satisfy AUTH-003's verification requirements before its implementation
commit lands."*

---

## AUTH-004

```
Authorizes:        creation of new, additive Fusion Engine implementation files for the
                   minimum C1 -> C2 -> C3 vertical slice: foundational types, C1
                   (Contribution/Placement Classifier — admission/validation only, no
                   automated semantic classification required), C2 (Provenance Ledger),
                   C3 (Contradiction/Compatibility Evaluator), one integration/pipeline
                   entrypoint, one hand-authored development fixture module, new
                   automated tests for the above, and optionally one minimal demo/
                   __main__ entrypoint
Target scope:      new files only, under a new top-level package (illustratively
                   `fusion_engine/`); minor filename/module-boundary adjustments within
                   this functional scope are permitted, expansion of responsibility
                   beyond it is not
Route:             operator authorization (direct act, permitting new-file
                   implementation of already-locked FE v0.1 requirements; no locked
                   text is amended and no existing-code hold requires release) →
                   recorded here for durability/discoverability → implement → verify
                   against the checklist below → commit
Granted by:        Kevin Brown, operator
Granted at:        2026-09-15 01:39 EDT, in session
Basis:             WorldCraft Fusion Engine Requirements & Architecture Specification
                   v0.1, LOCKED 2026-09-12 (`fusion_engine_requirements_v0.1.md`) —
                   §5 Source Model, §6 Source Preservation, §7 Contribution Types,
                   §8 Architectural Placement, §9/INV-01-08 (Interaction Provenance,
                   Authoritative Provenance, Recursive Provenance), §14/INV-09-11
                   (Contradiction Handling), INV-19 (Partial-Success Preservation);
                   ADR-001, ACCEPTED 2026-09-13
                   (`adr_001_fusion_engine_architecture_reconciliation.md`) — §2's
                   naming and responsibilities for C1/C2/C3, and AD-1's boundary that
                   the Fusion Engine does not read `POWER_REGISTRY`/`CHARACTER_REGISTRY`
                   or call `classify()`/`classify_fusion()`/`audit_power()`/
                   `ground_power()` as part of its own reasoning
Status:            granted; NOT YET EXERCISED — no edit has been made to any file as
                   of this recording
```

**What actually authorizes implementation, and what this entry is.** As with AUTH-003, these are
two different things:

- **The operator authorization** is Kevin Brown's own act, made by acknowledging the statement
  below. That act is what has legal force. It does not derive its authority from this file's own
  stated scope.
- **This AUTH-004 record** is the archive of that act — the durable, discoverable place recording
  that it was made, what it covers, and what it does not.

**On `authorizations.md`'s own stated scope.** As AUTH-003 already recorded (`:359-377`), this
file's introductory text describes itself as recording authorizations "to edit corpus text," and
whether that sentence's stated subject matter generally encompasses source code remains open. This
entry does not resolve that question either, and does not need to: like AUTH-003, its validity
rests on the operator act it records, not on a jurisdictional reading of this file's own
definition.

**Unlike AUTH-003, this entry does not release the FE Requirements §39 "Existing
WorldCraft-Visuals code — UNMODIFIED" hold.** New, additive files are not "existing"
WorldCraft-Visuals code within that hold's plain terms, so no release is required for them. What
this entry supplies instead is the operator authorization act that FE Requirements §41 and
ADR-001 §6 both state is still required before any Fusion Engine implementation — new files
included — may begin: *"implementation remains unauthorized"* until such an act occurs. The §39
hold itself remains fully in force for every existing file, exactly as before.

**This entry decides no new substantive question.** C1, C2, and C3's responsibilities are already
fixed by the locked FE v0.1 specification and ADR-001's accepted architecture, cited above. This
authorization grants permission to build already-governed behavior; it does not further specify
what that behavior must be beyond what those two documents already state.

### What the authorized work must do, stated behaviorally

1. New Fusion Engine code must not read `CHARACTER_REGISTRY` or `POWER_REGISTRY`, and must not
   call `classify()`, `classify_fusion()`, `audit_power()`, or `ground_power()` — per ADR-001 AD-1
   (`adr_001_....md:33-35`).
2. C1 must classify hand-authored Source properties by Contribution Type (§7) and Architectural
   Placement (§8), preserve the preservation-relevant constraints named in §6, and confirm each
   unfused property as Source-Derived (§9.1). Validation/admission of already-classified fixture
   data satisfies this; automated semantic classification is not required.
3. C2 must maintain one authoritative provenance state per tracked item (INV-01) as the sole
   source every other component reads from (INV-02), compute descendant provenance as the
   weakest link across required dependencies and each interaction/rule's own independently
   classified provenance (INV-04, INV-05), propagate that recursively through multi-hop chains
   without any hop resetting it (INV-06), propagate Unresolved dependencies (INV-07), and preserve
   Invented Bridge ancestry visibility throughout the dependency chain (INV-08).
4. C3 must be capable of returning each of Compatible, Conditionally Compatible, Incompatible, and
   Unresolved (§14), with refusal and Unresolved as legitimate successful results rather than
   exceptions, and must not launder a formal contradiction into a false compatible result through
   relabeling, suppression, or hidden exception (INV-11). Explicit deterministic predicates are
   sufficient; general semantic reasoning is not required.
5. The integration path must preserve an independently-classified contribution in the structured
   result even when another interaction's classification is Conditionally Compatible,
   Incompatible, or Unresolved — except where INV-07's own unresolved-dependency propagation
   already excludes that contribution (INV-19).
6. Development fixtures must be clearly labeled as synthetic/development data, must not be named
   or presented as canonical registry entries, and must not require any edit to
   `CHARACTER_REGISTRY` or `POWER_REGISTRY`.

### Relationship to Disposition 002 and GAP-4 — recorded explicitly, not left to be inferred

Disposition 002 (`docs/disposition_002_gap4_grounding_terminal_policy.md`) records Kevin's
substantive determination for GAP-4's eventual invariant. It is authoritative operator input for
future governing text, not an implementation authorization, and authorizes nothing here. This
entry is independent of it: the slice it authorizes does not implement, depend on, or presuppose
GAP-4's eventual resolution, because the authorized code never reaches `logic_auditor.py`'s
grounding layer at all (per AD-1, restated at item 1 above). **GAP-4 remains OPEN**, exactly as
before this entry.

### This authorization does NOT authorize

- Any edit to `logic_auditor.py`, `modality_classifier.py`, `mythos_sync.py`, `server.py`,
  `console.py`, `fantasy_kingdom_generator.py`, or `dashboard.html`. All must remain
  byte-identical.
- Any edit to `CHARACTER_REGISTRY` or `POWER_REGISTRY`.
- C4 (Dominance/Substantive-Participation Evaluator), C5 (Structured Reasoning Record), or C6
  (Presentation Renderer) implementation, in whole or in part.
- Resource-accounting implementation (FE §16/INV-13).
- Real WorldCraft-registry character ingestion into the Fusion Engine Source model.
- Any legacy-engine integration, server/API integration, or dashboard/UI work.
- Any edit to any existing test file (`test_engine.py`, `test_hypothesis_properties.py`), including
  a test-discovery configuration change. If one appears genuinely necessary during implementation,
  that necessity must be stopped on and reported rather than assumed to already be covered here.
- GAP-4 implementation, GAP-4 resolution, or any edit to `open_contract_gaps.md`.
- Any successor-contract work.
- Any unrelated cleanup or refactoring in any file this authorization touches or elsewhere.
- General release of the FE §39 existing-code UNMODIFIED hold. It remains in force for every
  existing file.
- Release of the successor-contract hold.
- Any amendment to `authorizations.md`'s introductory definition of what this register covers.

### Verification required before any commit under this authorization lands

- Diff touches only new files within the authorized implementation scope: the new Fusion Engine
  package (foundational types, C1, C2, C3, pipeline, fixtures), new Fusion Engine test files, and
  optional minimal demo/`__main__` entrypoint — every file named in the exclusion list above is
  absent from the diff.
- No import anywhere in the new code of `logic_auditor`, `modality_classifier`, or `mythos_sync`;
  no reference anywhere to `CHARACTER_REGISTRY` or `POWER_REGISTRY`.
- No C4-, C5-, or C6-shaped component is introduced anywhere in the diff.
- The full existing test suite (`test_engine.py`, `test_hypothesis_properties.py`) still passes,
  unmodified, confirming no accidental coupling was introduced.
- New tests cover at minimum: happy-path C1->C2->C3 execution; authoritative-provenance
  consistency; deterministic repeated execution; malformed/missing-input rejection; unresolved
  provenance propagation; an explicit contradiction/refusal case; and INV-19 partial-success
  preservation — plus foundational tests for provenance rank ordering, provenance-vs-compatibility
  type separation, weakest-link computation, multi-hop ancestry, and all four compatibility
  outcomes.
- Development fixtures are clearly labeled as synthetic/development data in their own text or
  docstrings.
- No unrelated refactor or cleanup accompanies the change.

**Acknowledgment** — records Kevin Brown's own determination, in his own words.

```
Acknowledged (operator): Kevin Brown
Acknowledged at:          2026-09-15 01:39 EDT
```

Statement:

*"I authorize creation of new, additive files implementing the minimum C1 -> C2 -> C3 Fusion
Engine vertical slice — foundational types, C1's admission/validation, C2's provenance ledger, C3's
compatibility evaluator, one integration entrypoint, one hand-authored development fixture, and new
automated tests — under a new top-level package, per the scope and behavioral requirements recorded
in this entry.

This authorization does not extend to `logic_auditor.py`, `modality_classifier.py`,
`mythos_sync.py`, `server.py`, `console.py`, `fantasy_kingdom_generator.py`, `dashboard.html`,
either registry, C4/C5/C6 implementation, resource accounting, real registry ingestion, legacy-
engine or server/dashboard integration, any existing test file, GAP-4 implementation or
`open_contract_gaps.md`, or any successor-contract work. The FE §39 existing-code UNMODIFIED hold
remains in force for every existing file, and the successor-contract hold remains intact.

I acknowledge that Disposition 002 is authoritative operator input for GAP-4's eventual governing
text and is not, and does not function as, an authorization of any kind — it authorizes nothing
here, and this entry authorizes nothing for GAP-4. GAP-4 remains OPEN.

This authorization does not itself declare the C1-C3 slice implemented or verified. The authorized
implementation must still satisfy this entry's verification requirements before its implementation
commit lands."*

---

## AUTH-005

```
Authorizes:        an independent operator determination narrowly releasing
                   FE Requirements §39's "Existing WorldCraft-Visuals code —
                   UNMODIFIED" hold, plus the implementation authority to
                   discharge Contract 002 I8 within that released surface only
Target functions:  logic_auditor.py::_grounding_candidates()
                   logic_auditor.py::ground_power()
                   logic_auditor.py::audit_power()
                   mythos_sync.py::build_legacy_profile() (audit_and_take
                   nested logic only)
                   dashboard.html::openCase() (audit-log/status rendering
                   and all-clear determination only)
                   dashboard.html::renderGrid() (aggregate audit-status
                   reporting only)
Target tests:      test_hypothesis_properties.py::Gap4UnresolvedFamilyTests::
                     test_unsanctioned_family_falls_through_to_the_blanket_default
                   test_hypothesis_properties.py::Gap4UnresolvedFamilyTests::
                     test_unsanctioned_family_is_reported_as_an_ordinary_transposition
                   test_hypothesis_properties.py::Gap4UnresolvedFamilyTests::
                     test_family_set_to_none_also_falls_through
                   plus new regression coverage per the Required Tests
                   section below
Route:             operator determination (independent act, releasing the
                   §39 hold for the named surface) → recorded here for
                   durability/discoverability → implement → verify against
                   the checklist below → commit
Granted by:        Kevin Brown, operator
Granted at:        2026-09-16, in session
Basis:             Contract 002 I8 ("Grounding-Terminal Halting and Causal
                   Preservation"), `contract_002_domain_resolution_invariants.md:190-230`,
                   LOCKED, governing invariant; GAP-4 CLOSED 2026-09-15
                   by `42427a6`, `open_contract_gaps.md:664-712`, naming both
                   fallback sites explicitly — Site 1 `logic_auditor.py:136`
                   (I8(b)) and Site 2 `logic_auditor.py:173-174` (I8(c))
                   (`open_contract_gaps.md:680-683`); the same closure record
                   stating in terms that "it does not authorize any
                   implementation of I8, Seam 2, or any Fusion Engine
                   component" (`open_contract_gaps.md:698-700`) — this entry
                   is what that closure withheld, and closure alone supplies
                   no implementation authority; Disposition 002
                   (`disposition_002_gap4_grounding_terminal_policy.md`),
                   acknowledged 2026-09-15, substantive determination that
                   both conditions halt to `GROUNDING_UNAVAILABLE` with no
                   new generic fallback — Disposition 002 itself likewise
                   authorizes nothing and supplies no implementation
                   authority on its own; ADR-001 Seam 2
                   (`adr_001_fusion_engine_architecture_reconciliation.md:78-84`),
                   confirming the fallback "always terminate[s] in a
                   concrete, legal power with no distinguishable 'unresolved'
                   signal"; Ruling 002 §5.3 (`ruling_002_family_taxonomy_integrity.md:445`),
                   requiring accepted and rejected components both reported,
                   with reason; Ruling 002 §5.4
                   (`ruling_002_family_taxonomy_integrity.md:316-339`), the
                   `Indomitable Will` exception this entry does not disturb;
                   FE Requirements §39, whose hold is released ONLY for the
                   scope named above, and which itself grants no
                   implementation authority — the separate implementation
                   determination below is what supplies that
Status:            granted; NOT YET EXERCISED — no edit has been made to
                   any file as of this recording
```

**What actually releases the hold, what actually authorizes implementation, and what this entry is.** Three separate things, kept separate on purpose, extending AUTH-003's two-act structure to three:

- **The §39 release** is Kevin Brown's own act, stated in his own words below. It releases the hold for the named surface only. It does not, by itself, authorize any implementation — releasing a hold removes a prohibition; it does not supply an affirmative grant.
- **The GAP-4 closure** (`42427a6`, `open_contract_gaps.md:664`) is a separate, prior act. Its own record states plainly that it "does not authorize any implementation of I8, Seam 2, or any Fusion Engine component" (`open_contract_gaps.md:698-700`). Nothing in this entry treats that closure as if it had.
- **The implementation authorization**, below, is a third, independent operator act. It is what actually permits code to be written. It presupposes the §39 release (without it, the named files remain held) but is not identical to it.
- **This AUTH-005 record** is the archive of all three, in the same durable/discoverable form every prior authorization uses. It creates none of the authority it records.

**Relationship to GAP-4's closure — stated because AUTH-004 could say the opposite and this entry cannot.** AUTH-004 authorized work that did not implement, depend on, or presuppose GAP-4's resolution, and recorded "GAP-4 remains OPEN" (`authorizations.md:580-581`, `:650`). That is no longer true of anything this entry touches: **GAP-4 is CLOSED**. This entry exists specifically to implement the invariant whose closure the register already recorded, and which the closure record itself named as unauthorized by the closure act alone. This entry supplies exactly that missing authorization, for the narrow surface named, and for no other purpose. This entry does not reopen, amend, or re-record GAP-4's closure.

### What the authorized work must do, stated behaviorally

Restated from Contract 002 I8(a)-(g), because an authorization that does not state what it is buying cannot be checked against what lands:

1. Where family resolution succeeds but no legitimate grounding candidate exists for the resolved family (`_grounding_candidates()`'s fallback at `:150-156`, reached via the `DEFAULT_TRANSPOSITIONS` constant at `:136`), grounding must halt — I8(b).
2. Where legitimate grounding candidates exist but none is legal under the fusion's modality constraints (`ground_power()`'s `if not candidates:` branch at `:173-174`), grounding must halt on the same basis — I8(c).
3. The terminal outcome for both (1) and (2) is `GROUNDING_UNAVAILABLE` — I8(d). Neither condition may search further, substitute a candidate, or manufacture one merely to return something concrete — I8(d).
4. No new generic or universal grounding fallback is authorized for either condition — I8(e).
5. The distinction between (1) and (2) — whether no legitimate candidate ever existed, or legitimate candidates existed but were all illegal — must remain available in authoritative, machine-readable state, recoverable by any downstream consumer — I8(f). No particular representation, schema, or field is prescribed.
6. **`GROUNDING_UNAVAILABLE` must not be classified, represented, routed, counted, or surfaced as either `TRANSPOSED` or `UNVERIFIED`, anywhere in the diff.** It is the distinct governed terminal outcome required by Contract 002 I8(d), with the I8(b)/I8(c) originating cause remaining machine-recoverable as required by I8(f). This is the governing constraint for items 7, 8, 10, and 11 below, stated once here so it is not read as weaker in any of them.
7. `audit_power()` must be changed so that it does not wrap either terminal outcome into its existing `state: "TRANSPOSED"` branch, and does not represent it via the existing `state: "UNVERIFIED"` branch either — per item 6. Its own docstring names `state` "the authority for downstream consumers"; an unmodified `audit_power()` would itself manufacture the exact misrepresentation item 6 forbids, because it currently wraps whatever `ground_power()` returns as a successful transposition unconditionally.
8. `audit_and_take()` (inside `build_legacy_profile()`, `mythos_sync.py:188-208`) must be changed so that `final = result["transposed_to"] or result["power"]` (`:206`) does not promote the original, declared-illegal power into `approved_powers` when the result is terminal. This is a demonstrated defect in existing code, not new design: as written today, that line would silently re-admit the excluded power the moment `ground_power()` starts returning `None`/a sentinel for a terminal case — exactly I8(d)'s forbidden "fall through to a concrete grounding," reproduced one call frame up.
9. The existing `audit_log` append in `audit_and_take()` (`:199-205`) is already generic over `result["state"]`/`result["message"]` and needs no change to carry a fourth state — the terminal result and its reason propagate through this path automatically once (7) and (8) land.
10. `dashboard.html::openCase()` must represent a `GROUNDING_UNAVAILABLE` audit-log entry distinctly, not through its current unconditional else-branch (`:538-546`, `class="audit-dot ok"`, no reason shown) — verified as an active misrepresentation, not an absence of presentation, because that branch is the literal fall-through for anything not `'transposed'`/`'unverified'`. Per item 6, the distinct representation must not itself be built by reusing the `'transposed'` or `'unverified'` branches. The all-clear determination (`:548`, gated on `transposed.length === 0 && unverified.length === 0`) must also stop asserting "All powers cleared — no transpositions needed" when a grounding-terminal entry is present.
11. **`renderGrid()`'s aggregate reporting must not make a fusion containing one or more `GROUNDING_UNAVAILABLE` audit entries indistinguishable, with respect to aggregate grounding/audit status, from a fusion containing none. `GROUNDING_UNAVAILABLE` must not be counted, classified, represented, or surfaced as either `TRANSPOSED` or `UNVERIFIED` merely to reuse an existing bucket. This requirement does not prescribe or independently authorize any particular new counter, badge, stat tile, or broader dashboard redesign. The implementation must use the minimum change necessary to preserve the distinct terminal outcome accurately in the aggregate view.**
12. Ruling 002 §5.4's `Indomitable Will` exception (`ruling_002_family_taxonomy_integrity.md:325-328`) is not deleted, generalized, or assumed available — I8(g). Its governing predicate (resolution within the human-excellence domain) has no implemented prover today (Disposition 002 §2); until one exists, every case reaching (1) or (2) above resolves to `GROUNDING_UNAVAILABLE`, never to `Indomitable Will`, regardless of which power is involved.
13. All existing, non-GAP-4 grounding behavior is unchanged. This is verifiable directly: every real `POWER_REGISTRY` entry (30/30) carries a sanctioned family with a legal LEGACY-rank kin, so no code path reachable with current registry data is altered by this authorization — confirmed, not assumed, by the read-only propagation analysis this entry is drafted from.

### This authorization does NOT authorize

- Any edit to `logic_auditor.py`, `mythos_sync.py`, or `dashboard.html` outside the six named functions/surfaces above.
- Any edit to `POWER_REGISTRY`, `TRANSPOSITION_MAP`, `CHARACTER_REGISTRY`, or any registry/taxonomy content.
- Any edit to `modality_classifier.py`, or any Seam 1 work. AUTH-003's scope and exclusions stand untouched.
- Any edit to `fusion_engine/`, any C1-C6 component, or `fusion_engine/tests/`. AUTH-004's scope and exclusions stand untouched; this entry does not extend it.
- Any edit to `open_contract_gaps.md`. GAP-4 is already CLOSED and this entry does not reopen, amend, or re-record that closure.
- GAP-5 — untouched, "proposed / not operative" exactly as the closure record left it (`open_contract_gaps.md:696-697`).
- Any edit to Contract 002, Ruling 002, Ruling 001, Contract 001, Disposition 002, or ADR-001 — all LOCKED or otherwise not amendable by this entry.
- Any new generic or universal grounding fallback, for either I8(b) or I8(c) — I8(e) is exclusionary, not merely silent.
- **Classifying, representing, routing, counting, or surfacing `GROUNDING_UNAVAILABLE` as either `TRANSPOSED` or `UNVERIFIED`, anywhere in the diff, including inside `dashboard.html`'s counters and all-clear text.** This does not authorize redesigning unrelated state machinery, or changing the existing meaning of `TRANSPOSED` or `UNVERIFIED` for any other case.
- Broadening Ruling 002 §5.4 by analogy, extension, or by treating its predicate as satisfied without an actual domain-resolution capability.
- Any dashboard redesign, new UI infrastructure, or new test framework introduced merely because `dashboard.html`/`server.py` currently have zero automated test coverage. The absence of existing coverage is not license to build coverage infrastructure beyond the narrowest mechanism that regression-guards the two authorized dashboard changes.
- Any edit to `server.py` or `console.py`. Both confirmed, by direct reading, to contain no status-dependent logic this entry's changes could affect.
- Any edit to `test_engine.py`. Confirmed by direct reading that every relevant assertion there draws from real, sanctioned-family registry data and is unaffected by this entry's changes; if implementation evidence shows otherwise, that is grounds to stop and report, not to proceed.
- Any edit to any test in `test_hypothesis_properties.py` other than the three named above, and the new coverage named below.
- Solving the `signature_ability = approved_powers[0]` all-terminal edge case (`mythos_sync.py:232`). Recorded as a known, currently-dormant limitation — the same structural dormancy property that keeps GAP-4 itself unreachable with current registry data keeps this edge case unreachable too. If implementation evidence shows the authorized changes make it reachable with current real data, that is grounds to stop and report, not to expand this authorization's scope to cover it.
- Any unrelated cleanup or refactoring in any file this authorization touches or elsewhere.

### Required tests

**Deliberate revision required** (fact-finding assertions pinning pre-fix behavior, explicitly not regressions to preserve):
- `test_hypothesis_properties.py::Gap4UnresolvedFamilyTests::test_unsanctioned_family_falls_through_to_the_blanket_default` — currently asserts `_grounding_candidates(name) == DEFAULT_TRANSPOSITIONS`; must assert the I8(b) terminal instead.
- `test_hypothesis_properties.py::Gap4UnresolvedFamilyTests::test_unsanctioned_family_is_reported_as_an_ordinary_transposition` — currently asserts `state == "TRANSPOSED"` and no `cautionary` field; must assert the new terminal state and that the two causes are distinguishable.
- `test_hypothesis_properties.py::Gap4UnresolvedFamilyTests::test_family_set_to_none_also_falls_through` — same fallback site as the first, `family: None` variant; same revision.

**Unchanged, confirmed by direct code reading, not assumed:**
- `test_missing_family_key_raises_rather_than_falling_through` — different code path (`family_of` raises `KeyError` before any fallback logic runs).
- `test_unregistered_power_never_reaches_grounding` — different code path (`audit_power`'s `UNVERIFIED` short-circuit, before grounding is attempted).
- `GeneratedInvariantTests` in the same file, and all of `test_engine.py` — both draw exclusively from `REGISTERED_POWERS = tuple(sorted(POWER_REGISTRY))`, real data only, which never reaches either dormant site.

**New regression coverage required** (none of this exists today — confirmed by full-file reads, not inferred):
- I8(c): a case where legitimate grounding candidates exist but all are illegal for the fusion. No existing test constructs this; every current GAP-4 test targets I8(b) only.
- I8(f): a case proving the I8(b) and I8(c) causes remain distinguishable from each other in the returned state, not just distinguishable from `APPROVED`/`TRANSPOSED`.
- `audit_power()` returns the terminal state, and not `TRANSPOSED` or `UNVERIFIED`, for both (b) and (c).
- `audit_and_take()`/`build_legacy_profile()` does not promote a terminal/rejected power into `approved_powers`.
- Existing valid (non-GAP-4) grounding behavior is unchanged — a regression check over real registry data, not merely inferred from the analysis above.
- The narrowest reasonable regression mechanism for the two authorized `dashboard.html` changes, covering both the `openCase()` distinct-representation requirement and the `renderGrid()` aggregate-accuracy requirement. No dashboard test framework exists today; this authorization does not license building one. Implementation must find or state the minimum mechanism (e.g., a pure-function extraction of the affected rendering logic, or a documented manual verification step) rather than treating the absence of a framework as permission to add one.

### Known residual limitation — recorded, not corrected, not legitimized

`mythos_sync.py:232`'s `signature_ability = approved_powers[0]` would raise `IndexError` if every candidate in every pool terminated `GROUNDING_UNAVAILABLE`. This is unreachable with current real registry data (same dormancy property as GAP-4 itself) and has no sanctioned fix under I8(e)'s prohibition on new universal fallbacks. This authorization does not correct it and does not legitimize the current absence of a fix. Encountering it during implementation is not grounds to expand this authorization's scope; that would require a separate authorization.

### Verification required before any commit under this authorization lands

- Diff touches only: the six named functions/surfaces, the three named test revisions, and the new tests required above.
- `modality_classifier.py`, `server.py`, `console.py`, `fantasy_kingdom_generator.py`, every file under `fusion_engine/`, and `open_contract_gaps.md` byte-identical to their pre-commit state.
- No edit to `POWER_REGISTRY`, `TRANSPOSITION_MAP`, or `CHARACTER_REGISTRY` content.
- The full existing test suite (`test_engine.py`, `test_hypothesis_properties.py`, `fusion_engine/tests`) run, not only the touched tests; every failure beyond the three intentionally-revised tests accounted for by name.
- No occurrence anywhere in the diff of `GROUNDING_UNAVAILABLE` being assigned `state`/`status` value `"TRANSPOSED"` or `"UNVERIFIED"`, and no occurrence of it being counted by any `'transposed'`-keyed or `'unverified'`-keyed filter.
- `renderGrid()`'s aggregate reporting, post-change, does not make a fusion containing one or more `GROUNDING_UNAVAILABLE` entries indistinguishable from a fusion containing none, and does not achieve this by counting or classifying `GROUNDING_UNAVAILABLE` as `TRANSPOSED` or `UNVERIFIED`. No new counter/badge/stat tile exists in the diff unless it is the minimum change necessary to satisfy this requirement.
- `Indomitable Will` does not appear as a returned grounding target from either I8(b) or I8(c)'s branch anywhere in the diff, absent an implemented, provable §5.4 domain predicate (none is authorized or expected to exist after this commit).
- The I8(b)/I8(c) distinction is present in the returned state in a form a new test can assert against — not merely asserted in a docstring or comment.
- No unrelated refactor or cleanup accompanies the change, in the touched files or elsewhere.

**Acknowledgment** — records Kevin Brown's own determinations and authorization, in his own words, given across two statements in this session.

```
Acknowledged (operator): Kevin Brown
Acknowledged at:          2026-09-16 14:50 EDT
```

Statement 1 — §39 release (as given, with the `renderGrid()` paragraph carried forward in its final, synchronized form per this entry's own correction):

*"I release the §39 UNMODIFIED hold, narrowly, for `logic_auditor.py::_grounding_candidates`, `logic_auditor.py::ground_power`, `logic_auditor.py::audit_power`, `mythos_sync.py::build_legacy_profile` (`audit_and_take` logic only), and the two demonstrated `dashboard.html` consumer surfaces: `openCase()`'s audit-log/status rendering and all-clear determination, and `renderGrid()`'s aggregate audit-status reporting — solely to implement and accurately surface Contract 002 I8(a)–(g), preserving I8(f)'s distinction between the two `GROUNDING_UNAVAILABLE` causes and I8(g)'s Ruling 002 §5.4 restriction exactly as written, and for no other purpose.

`renderGrid()`'s aggregate reporting must not make a fusion containing one or more `GROUNDING_UNAVAILABLE` audit entries indistinguishable, with respect to aggregate grounding/audit status, from a fusion containing none. `GROUNDING_UNAVAILABLE` must not be counted, classified, represented, or surfaced as either `TRANSPOSED` or `UNVERIFIED` merely to reuse an existing bucket. This requirement does not prescribe or independently authorize any particular new counter, badge, stat tile, or broader dashboard redesign. The implementation must use the minimum change necessary to preserve the distinct terminal outcome accurately in the aggregate view.

All other §39-held code, every other function or section of those files, and every other existing WorldCraft-Visuals file remain under the §39 UNMODIFIED hold exactly as recorded."*

Statement 2 — implementation authorization (as given):

*"I authorize the narrowly scoped implementation described by AUTH-005, and no broader work. The implementation may modify only the released functions and dashboard surfaces named in AUTH-005, together with the specifically authorized test revisions and new regression coverage, solely to enforce and accurately propagate Contract 002 I8(a)–(g).

The implementation must make both governed grounding-failure conditions halt as `GROUNDING_UNAVAILABLE`, preserve which condition occurred in machine-recoverable authoritative state, prevent either terminal from being converted back into a successful transposition or approved power downstream, and prevent the authorized dashboard surfaces from presenting the terminal as cleared, approved, `TRANSPOSED`, `UNVERIFIED`, or otherwise invisible in aggregate grounding/audit status.

Ruling 002 §5.4 remains exactly as governed. This authorization does not broaden or presume the `Indomitable Will` exception, authorize a domain resolver, create a generic fallback, modify registry or taxonomy content, touch GAP-5, modify the Fusion Engine/C2, reopen GAP-4, or authorize unrelated cleanup or refactoring.

The known all-terminal `signature_ability = approved_powers[0]` edge case remains outside this authorization. If implementation evidence shows that this authorization makes that condition reachable with current real registry data, stop and report rather than expanding scope.

AUTH-005 may be recorded in `docs/authorizations.md` with this implementation statement and the previously given §39 release statement. Recording AUTH-005 does not authorize anything beyond the exact scope AUTH-005 records."*

---

## Authorization Exercise and Closure

An authorization recorded in this register is a bounded, one-time grant.

This lifecycle rule governs the exercise and closure of entries recorded in this register. Its application to an existing entry does not determine, ratify, or generalize the register's subject-matter jurisdiction, including the unresolved question of whether future source-code authorizations generally belong in this register.

### 1. Grant state

At the time an authorization is granted and recorded, its operative lifecycle state is `GRANTED — NOT YET EXERCISED`.

Existing authorization records that express that grant-time state using formatting such as `granted; NOT YET EXERCISED` represent the same lifecycle state for purposes of this rule.

That state describes the authorization at the time of its grant. It does not constitute a perpetual assertion that the authorized act has never subsequently occurred.

### 2. Exercise and spend

For purposes of this rule, the `authoritative branch` is the repository branch whose landed state constitutes authoritative project history for the authorization at issue. Where an authorization does not expressly identify another branch or repository state for exercise, the authoritative branch is `main`.

An authorization becomes `EXERCISED AND SPENT` upon the first qualifying exercise: the first time any part of the authorized act, as scoped by that authorization, lands on the authoritative branch or otherwise reaches a repository state that the authorization expressly identifies as constituting exercise.

Exercise and spend are one atomic lifecycle transition. They are not separate sequential states.

There is no partial-exercise state. The first qualifying exercise spends the authorization in full. Any portion of the original authorized scope not exercised in that qualifying act carries no residual authority and requires independent authority before it may later be exercised.

Accordingly, where an authorization permits multiple edits, surfaces, components, tests, or other acts, the first qualifying exercise of any one or more of them spends the entire authorization unless that authorization expressly defines a different exercise condition.

Once an authorization is `EXERCISED AND SPENT`, the authority granted by that authorization may not be reused to authorize another edit, commit, merge, or governance act.

Any further act requires independent authority.

### 3. Closure recording

Exercise does not retroactively alter the historical fact that the authorization was unexercised when originally granted.

Accordingly, the original grant record, including its original `Status:` statement, must not be rewritten solely to reflect later exercise.

Exercise is recorded append-only within that authorization's entry by adding a closure record.

The closure record must identify:

* `Exercise status: EXERCISED AND SPENT`
* `Landed as:` the immutable commit SHA establishing the first qualifying exercise
* `Exercise recorded at:` the timestamp at which the closure record is added

Where the first qualifying exercise occurred through a pull request, the closure record should also identify:

* `Pull request:` the applicable PR number

Additional immutable repository evidence may be recorded when necessary to establish or preserve the exercise chain, but is not required merely because such evidence exists.

### 4. Exercise time and recording time

The act that exercises an authorization and the later act that records that exercise are distinct.

`Landed as:` identifies the repository event that first exercised and spent the authorization.

`Exercise recorded at:` identifies when that already-existing exercise was entered into this register.

A later closure record must not imply that the authorization remained operative between its actual exercise and the later recording of that exercise.

Absence or delay of a closure record does not preserve, restore, or reactivate authority that was already spent by a qualifying exercise.

### 5. Historical closure

An authorization exercised before adoption of this closure convention may be brought into conformity by appending a closure record supported by immutable repository evidence.

Such a record documents prior exercise; it does not newly exercise the authorization, recreate the authorization, extend it, or alter the scope originally granted.

Once this closure convention has been adopted by the operator, recording a historical closure whose first qualifying exercise is already established unambiguously by immutable repository evidence is a mechanical register-maintenance act and does not require a new operator acknowledgment for that individual closure.

Mechanical historical closure may record only what the immutable repository evidence establishes. It may not manufacture, presume, or supply missing evidence.

If the available repository evidence does not establish the first qualifying exercise unambiguously, the historical authorization must not be closed mechanically. The uncertainty must instead be surfaced for operator determination.

### 6. Scope and jurisdiction preservation

Closing an authorization does not amend, broaden, narrow, reinterpret, ratify, or supersede the authority originally granted.

The authorization's original scope, exclusions, conditions, acknowledgments, historical grant state, and any express unresolved questions remain part of the record.

Application of this lifecycle rule to an existing authorization establishes only that the recorded authorization was exercised and that its one-time authority is spent. It does not establish that the authorization's placement in this register resolved any previously open question about the register's general subject-matter jurisdiction or the proper placement of future authorizations.

### Adoption

Adopted by: Kevin Brown, operator
Adopted on: 2026-09-16 19:00 EDT

---

## Authorization Exercise and Closure — Amendment 1 (Closure Placement)

This is Amendment 1 to the `Authorization Exercise and Closure` rule adopted 2026-09-16. It
affects §3 ("Closure recording") only. The original September 16 text, and its own
`Adopted by: Kevin Brown, operator` / `Adopted on: 2026-09-16 19:00 EDT` block, remain
unedited and historically accurate as attesting to the rule as it read on that date. This
amendment does not retroactively alter what that adoption attested to.

### What this amendment adds

§3's general rule is unchanged and remains the default: a closure record is recorded
append-only within that authorization's own entry.

**Narrow exception.** Where recording a closure record within that authorization's own entry
would cause an existing citation — from a document that cannot itself be corrected, including
but not limited to a document carrying LOCKED status — to become a stranded citation (a
citation that would no longer accurately identify the material it presently identifies), the
closure record for that authorization may instead be recorded in a dedicated, append-only
closure section placed at the tail of this register, after every existing AUTH entry and after
this lifecycle rule's own text.

This exception does not apply merely because an insertion would change a line number. It
applies only where the shift would cause a citation to stop identifying its intended material,
and only where that citation cannot be corrected by a compliant, separately authorized edit to
the document that carries it. An ordinary citation in an editable, unattested document is not,
by itself, evidence that this exception applies.

Convenience, consistency of formatting, or ease of future maintenance are not evidence that
this exception applies and do not trigger it.

### Attribution requirement for a remotely placed closure

A closure record placed under this exception must identify, with no ambiguity, which
authorization it closes, by AUTH number, and must contain every field §3 already requires:
`Exercise status:`, `Landed as:`, `Exercise recorded at:`, and `Pull request:` where applicable.

### What this amendment does not do

It does not change the meaning of `GRANTED — NOT YET EXERCISED`, `EXERCISED AND SPENT`, first
qualifying exercise, the authoritative-branch definition, express alternate exercise
conditions, atomic exercise/spend, the no-partial-exercise/no-residual-authority rule,
`Landed as:`, `Exercise recorded at:`, PR evidence, or any historical-closure eligibility
requirement in §5. A closure record — whether placed in-entry or under this exception — may
still be added only for an authorization whose first qualifying exercise is already
established unambiguously by immutable repository evidence; this amendment supplies no
evidence and creates no new closure eligibility.

It does not authorize any edit to any document other than `docs/authorizations.md`, and no
edit to any LOCKED document under any circumstance. It creates no citation-repair authority
and no general reference-maintenance power.

It does not address, resolve, or imply resolution of the unresolved question preserved by this
rule's own opening paragraph and §6, concerning whether future source-code authorizations
generally belong in this register.

### Adoption

Adopted by: Kevin Brown, operator
Adopted on: 2026-09-16 20:36 EDT

---

## AUTH-006

```
Authorizes:        creation of one new top-level file, test_regression_case_001.py,
                   protecting Regression Case 001 against recurrence of the
                   unauthorized Hashirama Senju x William Vangeance profile
Target scope:      one new file, repository root; no existing file modified;
                   no existing-code hold other than the one scope determination
                   below is touched
Route:             operator determination (independent act; FE Requirements
                   §39 scope determination, recorded below) -> recorded here ->
                   implement on a dedicated branch -> verify against the
                   checklist below -> PR -> merge
Granted by:        Kevin Brown, operator
Granted at:        2026-10-24, in session
Basis:             Ruling 001 §6, Normalization Regression Case 001
                   (`ruling_001_canonicalization_policy.md`), naming
                   "Unknown character/power silently became GROUNDED" as
                   failure #1 under Invariant 1; the preserved exhibit
                   `docs/evidence/regression_case_001.json` (sha256
                   3fa4d990c7877b63a5796bf33c43c28a0dc0c66f7c1df91d0279ffcb50fb86ac,
                   see `docs/evidence/README.md`); AUTH-003 (Seam 1
                   conformance, implemented at `c7f0ab7`); FE Requirements
                   §39, whose hold is neither released nor modified by this
                   entry
Status:            granted; NOT YET EXERCISED — no file within the scope of
                   this authorization has been created as of this recording
```

**What actually authorizes this, and what this entry is.** Two operator acts and one record, kept
separate on purpose:

- **The §39 scope determination** is Kevin Brown's own act, stated in his own words below. It
  determines that one named additive file lies outside the existing-code hold. It releases nothing
  and grants no implementation permission.
- **The AUTH-006 authorization** is Kevin Brown's own act, stated in his own words below. It is
  what permits the one implementation slice.
- **This AUTH-006 record** is the archive of those acts — the durable, discoverable place recording
  that they were made, what they cover, and what they do not. It creates no authority. Appending
  this record is a documentation-only act; it is not the implementation slice and does not exercise
  AUTH-006.

**Preserved issuance record (outside the repository, not part of the corpus).** The operator's
issuance message was preserved verbatim in `WorldCraft-Evidence` before this entry was written:

- Path: `C:\Users\User\WorldCraft-Evidence\OPERATOR_ISSUANCE_FE_SECTION_39_SCOPE_AND_AUTH_006_20261024T210928-0400.txt`
- Size: 8768 bytes
- SHA-256: `29f6b124dbf4db0122e90f4a4430178493b9f9454581f9cd8db464e15b7d68ff`
- Written: 2026-10-24 21:09:49 -0400 (file modification time — when the record was written, not
  necessarily when the operator sent the message)
- Form: UTF-8, LF, no BOM, no trailing newline. Transcribed by Claude Code from the message as
  received in session; byte-level identity with the operator's original transmission is not
  independently verifiable from inside the session.

The quoted blocks below are generated from that file mechanically, not retyped.

### Operator statement

> I hereby issue the following two operator acts.

### FE Requirements §39 scope determination (operator, verbatim)

> I determine that creating the new top-level file `test_regression_case_001.py`, without modifying any existing repository file, is additive work outside the FE Requirements §39 hold on existing WorldCraft-Visuals code.
>
> This determination applies only to that named file.
>
> All existing-code holds remain unchanged. This determination alone grants no implementation permission.
>
> AUTH-004's treatment of additive files is precedent, not the source of this independent determination.

### AUTH-006 authorization (operator, verbatim)

> I authorize one implementation slice: creation of the new top-level file `test_regression_case_001.py` to protect Regression Case 001 against recurrence of the unauthorized Hashirama Senju × William Vangeance profile.
>
> This authorization is single-use and subject to the existing Authorization Exercise and Closure rule in `docs/authorizations.md`.
>
> ### Authorized scope
>
> - Create only `test_regression_case_001.py` in the repository root.
> - Read `docs/evidence/regression_case_001.json` without modifying it.
> - Use standard-library `unittest` and existing public functions.
> - Implement the permanent regression detector and separately named baseline test.
> - Work on a dedicated branch, verify the implementation, and prepare a PR.
>
> ### Required test behavior
>
> 1. Derive the exact character names and dominance value `50` from the preserved exhibit.
>
> 2. Reject the unauthorized `GROUNDED` classification with the `unknown` tag. Neither condition alone constitutes the prohibited combination.
>
> 3. Reject a `lore_summary` containing `"Unknown Entity"`.
>
> 4. Reject the exact Espionage / One-Inch Punch / Psychological Mastery power set. Do not reject an individual power or a larger set merely because it contains those powers. Document that this check is supplementary because the original power draw was random.
>
> 5. Use a generated-profile-field denylist for `CAUTIONARY` results, not a result-key allowlist. The denylist covers:
>    - `approved_powers`
>    - `power_families`
>    - `dominant_family`
>    - `signature_ability`
>    - `influence_pattern`
>    - `rhetorical_style`
>    - `lore_summary`
>    - `audit_log`
>    - `biome`
>
>    Do not prohibit a future `reason` field merely because it adds a key to the result.
>
> 6. Verify that the permanent detector identifies the preserved exhibit's failure signatures. The detector must not pass vacuously.
>
> 7. Keep the registry-absence precondition in the baseline test only. The permanent regression tests must not depend on either character remaining unregistered.
>
> 8. Keep permanent regression protection independent of the current `CAUTIONARY` baseline.
>
> 9. Include a separately named baseline test confirming the current `4cedae0` behavior: `CAUTIONARY`, no modality, and no generated profile. Its docstring must explain that a future authorized resolver change may require a separately authorized modification of this existing baseline test.
>
> 10. If randomness is involved, save the random state, seed deterministically, and restore the state afterward. Do not use repeated random trials as a substitute for deterministic verification.
>
> 11. Suppress console output during test execution using an appropriate standard-library mechanism.
>
> ### Explicit exclusions
>
> - No modifications to existing source files.
> - No modifications to existing test files.
> - No modifications to character registries, evidence, CI configuration, or lore.
> - Do not call `save_to_matrix` or `export_for_web`.
> - Do not modify `containment_matrix.json`.
> - Do not implement reason-travel remediation.
> - Do not modify dashboard rendering or case-detail behavior.
> - Do not implement a resolver.
> - Do not undertake successor-contract work.
> - Do not modify or release any other §39 hold.
> - No `Co-Authored-By` trailer in any commit.
> - No `"Generated with Claude Code"` line in the PR body.
>
> The implementation authorization covers one new test file only. The separate documentation-only recording act described below is not part of that implementation-file allowance.

### Implementation sequence after recording (operator, verbatim)

The operator's Stage A (preservation and recording of this entry) is the act that appends this
record. The operator's Stage B follows, and its gate is part of this authorization:

> Stage B may begin only after Stage A has been recorded, verified, pushed with my approval, and separately released to proceed.
>
> 1. **Create a dedicated implementation branch from `main` at the pushed Stage A documentation commit.**
>
> 2. Create only the authorized top-level file `test_regression_case_001.py`.
>
> 3. Implement the permanent regression detector and separately named baseline test according to §2.
>
> 4. Run:
>    - The new regression test.
>    - The existing `test_engine` suite.
>    - The existing `fusion_engine/tests` suite.
>    - The applicable CI test-discovery command.
>
> 5. Verify that `docs/evidence/regression_case_001.json` remains unchanged and has SHA-256:
>
>    `3fa4d990c7877b63a5796bf33c43c28a0dc0c66f7c1df91d0279ffcb50fb86ac`
>
> 6. Verify that `containment_matrix.json` remains byte-identical to its pre-test state.
>
> 7. Verify that the implementation diff against the pushed Stage A documentation commit contains exactly one added file, `test_regression_case_001.py`, and no modified or deleted files.
>
> 8. Commit without a `Co-Authored-By` trailer.
>
> 9. Obtain my explicit confirmation before pushing the implementation branch.
>
> 10. Obtain separate explicit confirmation before opening the PR.
>
> 11. Verify the PR's CI results and report the authorization's exercise status according to the existing Authorization Exercise and Closure rule.
>
> Do not claim AUTH-006 is spent merely because a branch commit exists. Apply the existing lifecycle rule to determine when the qualifying exercise occurs.

### Boundaries (operator, verbatim)

> The following issues remain outside AUTH-006:
>
> - The dashboard crash when `renderGrid()` encounters a `CAUTIONARY` result with `modality: null`.
> - The separate `openCase()` handling of nullable modality and future reason display.
> - The missing governed reason in the returned `CAUTIONARY` result.
> - Resolver implementation and domain/family resolution.
> - Successor-contract Draft v1 and its fidelity findings.
> - Any additional FE Requirements §39 hold release.
>
> The dashboard and reason-travel issues are candidates for a separately scoped future AUTH-007, not permission to change them now.
>
> Do not silently broaden AUTH-006 to repair related defects.
>
> Do not introduce additional governance work unrelated to the authorized regression test.

### Lifecycle

AUTH-006 is subject to the `Authorization Exercise and Closure` rule in this register
(`authorizations.md:833` onward) and defines no exercise condition of its own, so that rule's
defaults apply. Appending this entry is not a qualifying exercise. A commit on an implementation
branch is not, by itself, a qualifying exercise. Exercise status and any closure record are
determined under that rule when the time comes and are not asserted here.

### On `authorizations.md`'s own stated scope

Recorded explicitly, as AUTH-003 recorded it (`authorizations.md:359-377`):

1. `authorizations.md`'s introductory text (`authorizations.md:3-5`) describes the register as
   recording authorizations "to edit corpus text". Read strictly, that sentence does not mention
   source code or test files.
2. This entry does **not** determine that the register's subject matter generally encompasses source
   code or tests, and decides nothing about the register's jurisdiction over code.
3. This entry does **not** expand or amend the register's introductory definition, and does not
   depend on it being read broadly.
4. The §39 scope determination and the AUTH-006 authorization are independent operator acts; their
   authority comes from Kevin Brown's own determination, not from this register's jurisdiction.
5. Whether future code authorizations generally belong in this register, and under what definitional
   revision, is **not decided here** and remains open
   (`authorizations.md:837` records the same reservation).
6. AUTH-006's validity does not depend on resolving that question. If the register's scope is later
   formally extended to code, or code authorizations are later routed elsewhere, this entry's
   validity is unaffected either way.
7. AUTH-004's treatment of additive files (`authorizations.md:532-534`) is precedent only. The
   operator stated that it is not the source of the §39 scope determination above.

### Placement

This entry is appended after the final line of the register as it stood at `4cedae0` (line 980),
at the operator's direction, so that no existing line moves. Its position after the lifecycle rule
and Amendment 1 carries no meaning, and it amends neither.

### AUTH-006 — Closure record

```
Exercise status:        EXERCISED AND SPENT
Landed as:              2e5cba46ad75e07562d161a00b1f4bed48749553
Pull request:           #5
Exercise recorded at:   2026-10-24 22:27:38 -0400
```

The first qualifying exercise was the merge of PR #5 into `main`, a merge commit made
2026-10-25T02:23:57Z (2026-10-24 22:23:57 -0400). Under "Authorization Exercise and Closure" §2,
that is the first time any part of the authorized act landed on the authoritative branch. This
record was added later; per §4 it documents an exercise that had already occurred and does not
imply AUTH-006 remained operative between the merge and this recording.

Recorded because the merge SHA alone does not identify which reviewed commit was merged:

- Second parent of the merge: `8b9409e5c20e7edb343b6fbedc0216bf6f0ff677`, the implementation commit, landed unchanged.
- The merge adds exactly one file, `test_regression_case_001.py`, and modifies no existing file.
  Its SHA-256 on `main` is `5cebe62e734edaa200afb04b0398fa0651ff363c274f140bd4ba067489babe44`.

Per §6, this closure does not amend, broaden, narrow, reinterpret, ratify, or supersede
AUTH-006's scope. AUTH-006's grant record, including its original `Status:` line, is unchanged
and the question of the register's jurisdiction over code remains as the grant record left it.
This record authorizes nothing further, including any future AUTH-007 candidate.

---

## AUTH-007

```
Authorizes:        two bounded edits to dashboard.html and one new top-level test
                   file, so that a CAUTIONARY entry (modality: null) neither crashes
                   renderGrid() nor causes loadMatrix() to report a false
                   missing-file message
Target scope:      dashboard.html::renderGrid() (card template, entries whose
                   modality is null only)
                   dashboard.html::loadMatrix() (error handling only)
                   one new top-level test file under test_*.py discovery
Route:             operator determination (independent act; FE Requirements
                   §39 release, recorded below) -> implement on a dedicated
                   branch -> verify against the checklist below -> this entry lands
                   in the same PR as the fix -> operator review of the diff and
                   test evidence -> PR merge on the operator's explicit approval ->
                   closure record
Granted by:        Kevin Brown, operator
Granted at:        2026-10-25, in session
Basis:             Ruling 001 §4 (`ruling_001_canonicalization_policy.md:209-218`),
                   under which a CAUTIONARY result carries no modality and emits
                   no fusion output; `mythos_sync.py:159-165`, which returns
                   `{"fusion_name", "state": "CAUTIONARY", "modality": None}`;
                   `server.py:48-50`, which persists that result into
                   `containment_matrix.json`; the AUTH-006 boundaries
                   (`authorizations.md:1159-1168`), which named this crash as
                   outside AUTH-006 and as a candidate for a separately scoped
                   future AUTH-007; FE Requirements §39
                   (`fusion_engine_requirements_v0.1.md:1397`, `:1402`), whose
                   hold is released ONLY for the two surfaces named above
Status:            granted; NOT YET EXERCISED — no file within the scope of
                   this authorization has landed on main as of this recording
```

**What actually authorizes this, and what this entry is.** Three operator acts and one record, kept
separate on purpose:

- **Act 1 — the §39 release** is Kevin Brown's own act, stated in his own words below. It removes
  a prohibition and grants nothing.
- **Act 2 — the implementation authorization** is Kevin Brown's own act. It is what permits the two
  `dashboard.html` edits.
- **Act 3 — the new-file determination** is Kevin Brown's own act. It is what permits the one new
  test file.
- **This AUTH-007 record** is the archive of those acts. It creates no authority. Per the operator's
  issuance, the acts take effect on issue and the operator stated that implementation may begin
  before this entry lands; this entry lands in the same PR as the fix.

**Issuance record.** The operator's issuance message is quoted below as received in session. It was
not separately preserved outside the repository before this entry was written, so byte-level identity
with the operator's original transmission is not independently verifiable from inside the session.

### Operator statement

> AUTH-007 — issued by the operator, 2026-10-25. Three separate acts.

### Act 1 — §39 release (operator, verbatim)

> I release the FE §39 UNMODIFIED hold on dashboard.html, limited to two surfaces: (a) the renderGrid() card template’s handling of entries whose modality is null, and (b) loadMatrix()’s error handling. Every other function or section of dashboard.html, and all other §39-held code, remain held exactly as recorded. This release removes a prohibition and grants nothing.

### Act 2 — Implementation authorization (operator, verbatim)

> I authorize exactly:
>
> In renderGrid(), entries with modality == null get their own card: badge text from f.state, no signature or biome lines, no onclick, no invented reason text.
> In loadMatrix(), fetch failures and rendering failures are reported separately. The missing-file message appears only when the fetch fails or returns a non-OK response. A rendering exception is shown as a rendering failure and logged to the console with its error message. Neither kind of failure is silently discarded, and no cause is invented for either.

### Act 3 — New-file determination (operator, verbatim)

> I authorize one new top-level test file under test_*.py discovery. It runs the dashboard script under node in a vm with a fake DOM and in-memory fetch. It fails, and does not skip, if node is unavailable. Its fixture is the literal CAUTIONARY stub dict, not build_legacy_profile(). It never calls save_to_matrix or export_for_web and never touches containment_matrix.json. It asserts:
>
> for [normal entry, CAUTIONARY stub], one card renders per entry and no missing-file message appears;
> a forced rendering exception does not produce the missing-file message;
> a failed fetch still produces it.
>
> It must fail against the current dashboard.html and pass after the fix.

### Explicit exclusions (operator, verbatim)

> Exclusions: openCase() in full, including reason display; CAUTIONARY persistence in server.py; the governed CAUTIONARY reason (Contract 003 I5); the “Total” tile; the Hypothesis flake and all existing tests; CI config; resolver work; successor-contract work; every other §39 hold; AUTH-005 closure.

### Verification (operator, verbatim)

> Verification: all CI suites pass; the new test fails before the fix and passes after; containment_matrix.json is byte-identical; the diff touches only dashboard.html, the new test file, and docs/authorizations.md.

### Recording and attribution (operator, verbatim)

> Recording: this message is the authorization and takes effect on issue, so implementation may begin now. The AUTH-007 entry in docs/authorizations.md records it and lands in the same PR as the fix. A closure record follows the merge. If you find any provision requiring the register entry to land before implementation, stop and report it with the citation before writing code.
>
> Attribution: no Co-Authored-By trailer and no “Generated with Claude Code” line on AUTH-007 commits or PRs.
>
> AUTH-007 is exercised and spent on merge to main. It authorizes nothing further.

### Merge gate (operator instruction, same message)

> Before merging, stop and present the diff and test evidence (including the pre-fix failure) for operator review. Do not merge without my explicit approval

### Provision check required by the recording instruction

The operator directed that any provision requiring this entry to land before implementation be
reported before code was written. A pattern search across all of `docs/authorizations.md`, together with
full reads of the `Authorization Exercise and Closure` rule and its Amendment 1, AUTH-005 and AUTH-006,
found no such requirement. The "recorded, then implement" sequences in AUTH-005 and AUTH-006 are routes
stated in those entries and are not a general rule. AUTH-001 to AUTH-004 were searched by pattern but not
read in full, and the search covered `docs/authorizations.md` only; it was not an exhaustive sweep of the
governance corpus.

### Lifecycle

AUTH-007 is subject to the `Authorization Exercise and Closure` rule in this register
(`authorizations.md:833` onward). The operator's issuance states that AUTH-007 is exercised and spent on
merge to `main`, which is that rule's default exercise condition (§2). Appending this entry is not a
qualifying exercise. A commit on an implementation branch is not, by itself, a qualifying exercise. A
closure record follows the merge; exercise status is determined under that rule when the time comes and
is not asserted here.

### On `authorizations.md`'s own stated scope

Recorded explicitly, as AUTH-003 and AUTH-006 recorded it:

1. `authorizations.md`'s introductory text (`authorizations.md:3-5`) describes the register as
   recording authorizations "to edit corpus text". Read strictly, that sentence does not mention
   source code or test files.
2. This entry does **not** determine that the register's subject matter generally encompasses source
   code or tests, and decides nothing about the register's jurisdiction over code.
3. This entry does **not** expand or amend the register's introductory definition, and does not
   depend on it being read broadly.
4. The §39 release, the implementation authorization and the new-file determination are independent
   operator acts; their authority comes from Kevin Brown's own determination, not from this register's
   jurisdiction.
5. Whether future code authorizations generally belong in this register, and under what definitional
   revision, is **not decided here** and remains open (`authorizations.md:837` records the same
   reservation).
6. AUTH-007's validity does not depend on resolving that question.

### Placement

This entry is appended after the final line of the register as it stood at `40247cd` (line 1234), so
that no existing line moves. Its position after AUTH-006 and its closure record carries no meaning, and
it amends neither.

### Review clarifications — 2026-10-25 (not part of the original AUTH-007 authorization)

This note is a record of two operator directions given during review of the implementation diff, after
the three acts above were issued. It is separate from the verbatim issuance, which is unchanged. It
adds no scope to the issuance, and it releases no further hold. The two directions below were given by
the operator in the review response of 2026-10-25, quoted verbatim:

1. Fetch failures — console log:

> Fetch failures: add a console log of the fetch error inside loadMatrix(). The missing-file message stays unchanged.

   Implemented in `loadMatrix()`'s fetch stage only: the fetch exception's message is logged with
   `console.error`. The missing-file message text is unchanged. A non-OK response throws nothing and so
   logs nothing.

2. Test assertion — no case-detail trigger on a null-modality card:

> Add a test assertion that a null-modality card carries no onclick and no case-detail trigger. This verifies Act 2's existing requirement.

   Implemented as one added test in the AUTH-007 test file. It asserts that the CAUTIONARY card carries
   neither `onclick` nor `openCase`, and that the normal card does carry `onclick`, so the check cannot
   pass vacuously.

Nothing in this note changes the issuance's scope, exclusions or verification requirements.

### AUTH-007 — Closure record

```
Exercise status:        EXERCISED AND SPENT
Landed as:              cedc43fe37cba7d6ee658f28270b17f6ab1ae823
Pull request:           #6
Exercise recorded at:   2026-10-25 23:16:46 -0400
```

The first qualifying exercise was the merge of PR #6 into `main`, a merge commit made
2026-10-25T23:15:35-04:00 (2026-10-26T03:15:35Z; GitHub reports `mergedAt` 2026-10-26T03:15:36Z). Under
"Authorization Exercise and Closure" §2, that is the first time any part of the authorized act landed on
the authoritative branch. This record was added later; per §4 it documents an exercise that had already
occurred and does not imply AUTH-007 remained operative between the merge and this recording.

Recorded because the merge SHA alone does not identify which reviewed commits were merged:

- First parent of the merge: `40247cda7c251b0fb330512affe115396974e080`, the prior `main`.
- Second parent of the merge: `7edd947896b4fc18167e41f566c022db76a4a19f`, the PR head the operator
  approved for merging, landed unchanged. The PR carried two commits, `eb96b70` and `7edd947`, and no
  others. The merge was made as a merge commit, not a squash or rebase, as the operator's merge approval
  directed.
- The merge changes exactly three files relative to the prior `main`: `dashboard.html` (modified),
  `docs/authorizations.md` (appended; no existing line changed) and `test_dashboard_null_modality.py`
  (added). On `main`, `dashboard.html` has SHA-256
  `93555a8f8c3577b8e088d256b953fae304a9abfce2a682b8201f7f3cf9dc6122` and `test_dashboard_null_modality.py`
  has SHA-256 `af938607571c4636f51618a99df77aab09d5fda862291d3f4f49672022b8bc49`.
- CI: PR run 40262915948 on the approved head, and push run 40263186470 on the merge commit; `test (3.10)`,
  `test (3.11)` and `test (3.12)` completed with conclusion `success` in both runs.
- Neither commit in the PR nor the merge commit carries a `Co-Authored-By` trailer or a "Generated with"
  line, and the PR body carried none, as the operator's attribution instruction directed.
- `containment_matrix.json` is not tracked by git; its SHA-256 on the working machine was
  `3FA4D990C7877B63A5796BF33C43C28A0DC0C66F7C1DF91D0279FFCB50FB86AC` before the implementation and after
  the merge. That is a local observation, not repository evidence.

Per §6, this closure does not amend, broaden, narrow, reinterpret, ratify, or supersede AUTH-007's scope.
AUTH-007's grant record, including its original `Status:` line and the "Review clarifications" note, is
unchanged, and the question of the register's jurisdiction over code remains as the grant record left it.
This record authorizes nothing further, including any AUTH-008 or any other work.

---

## AUTH-008

```
Authorizes:        one escaping helper and its use in both card branches of
                   dashboard.html's renderGrid(), so that matrix-derived text
                   renders as text rather than being interpreted as HTML, plus one
                   new top-level test file
Target scope:      dashboard.html::renderGrid() (both card-template branches: the
                   null-modality card and the normal card)
                   dashboard.html Helpers section (one new helper, esc(v), only)
                   one new top-level test file under test_*.py discovery
Route:             operator determination (independent act; FE Requirements
                   §39 release, recorded below) -> implement on a dedicated
                   branch -> verify against the checklist below -> this entry lands
                   in the same PR as the fix -> operator review of the diff and
                   test evidence -> PR merge on the operator's explicit approval ->
                   closure record
Granted by:        Kevin Brown, operator
Granted at:        2026-10-27, in session
Basis:             a read-only AUTH-008 candidate assessment run in session on
                   2026-10-27, which found every matrix-derived value in
                   renderGrid()'s card template (`dashboard.html:485-505` at
                   `a910ecb`) inserted into HTML without escaping, with a
                   CAUTIONARY stub's `fusion_name` the one field reachable with
                   typed text (`modality_classifier.py:63-69`, `mythos_sync.py:161-165`,
                   `server.py:48-50`); GitHub issue #7 item 4 ("HTML escaping"),
                   which records the finding as backlog and grants nothing; AUTH-007
                   (`authorizations.md:1295`, `:1316`), whose §39 release and
                   exclusions left `openCase()` and every other section of
                   `dashboard.html` held and which is exercised and spent; FE
                   Requirements §39 (`fusion_engine_requirements_v0.1.md:1397`,
                   `:1402`), whose hold is released ONLY for the surfaces named above
Status:            granted; NOT YET EXERCISED — no file within the scope of
                   this authorization has landed on main as of this recording
```

**What actually authorizes this, and what this entry is.** Three operator acts and one record, kept
separate on purpose:

- **Act 1 — the §39 release** is Kevin Brown's own act, stated in his own words below. It removes
  a prohibition and grants nothing.
- **Act 2 — the implementation authorization** is Kevin Brown's own act. It is what permits the
  `dashboard.html` edits.
- **Act 3 — the new-file determination** is Kevin Brown's own act. It is what permits the one new
  test file.
- **This AUTH-008 record** is the archive of those acts. It creates no authority. Per the operator's
  issuance, the acts take effect on issue and the operator stated that implementation may begin
  before this entry lands; this entry lands in the same PR as the fix.

**Issuance record.** The operator's issuance message is quoted below as received in session. It was
not separately preserved outside the repository before this entry was written, so byte-level identity
with the operator's original transmission is not independently verifiable from inside the session.
Act 3 is quoted in a code fence so that the markup-like test string in it renders as text; its words
are verbatim.

### Operator statement

> AUTH-008 — issued by the operator, 2026-10-27. Three separate acts.

### Act 1 — §39 release (operator, verbatim)

> I release the FE §39 UNMODIFIED hold on dashboard.html, limited to: (a) both branches of the renderGrid() card template (the null-modality card and the normal card), and (b) the Helpers section, solely to add one escaping helper. openCase() and every other function or section of dashboard.html, and all other §39-held code, remain held exactly as recorded. This release removes a prohibition and grants nothing.

### Act 2 — Implementation authorization (operator, verbatim)

> I authorize exactly:
>
> One helper esc(v) in the Helpers section that returns String(v) with &, <, >, " and ' replaced by their HTML entities.
> In both renderGrid() card branches, wrap every matrix-derived value inserted into HTML text or attributes in esc(). Comparisons and logic keep using raw values. No other change to card structure, classes, onclick behavior or visible text.

### Act 3 — New-file determination (operator, verbatim)

```text
I authorize one new top-level test file under test_*.py discovery. It may import helper functions from test_dashboard_null_modality.py but must not modify that file. It fails, and does not skip, if node is unavailable. It never calls save_to_matrix or export_for_web and never touches containment_matrix.json. Using the hostile string <img src=x onerror=alert(1)>&"', it asserts:

for a CAUTIONARY stub with a hostile fusion_name: no raw <img in the grid, the escaped form present, the unescaped card-name text equals the hostile string, two cards render, and the stub card has no onclick;
for a normal card, as a subtest per field (fusion_name, signature_ability, biome, id): no raw <img and the escaped form present;
a hostile modality or state cannot break out of a class attribute;
a benign fixture including “Rhetoric & Legacy” renders the same visible text as before.

It must fail against the current dashboard.html and pass after the fix. The existing AUTH-007 tests must still pass unchanged.
```

### Explicit exclusions (operator, verbatim)

> Exclusions: openCase() in full (Slice B); server.py, including CORS, Content-Type handling, binding and CSP; the fusion engine; loadMatrix(); the stat tiles and every other issue #7 item; all existing tests; CI config; AUTH-005 closure; resolver and governed-reason work.

### Verification (operator, verbatim)

> Verification: all CI suites pass; the new test fails before the fix and passes after; containment_matrix.json is byte-identical; the diff touches only dashboard.html, the new test file and docs/authorizations.md.

### Recording and attribution (operator, verbatim)

> Recording: this message is the authorization and takes effect on issue. The AUTH-008 entry in docs/authorizations.md records it and lands in the same PR as the fix. A closure record follows the merge. If you find any provision requiring the entry to land before implementation, stop and report it with the citation before writing code.
>
> Attribution: no Co-Authored-By trailer and no “Generated with Claude Code” line on AUTH-008 commits or PRs.

### Merge gate (operator instruction, same message)

> Before merging, stop and present the diff and test evidence (including the pre-fix failure) for operator review. Do not merge without my explicit approval.
>
> AUTH-008 is exercised and spent on merge to main. It authorizes nothing further.

### Provision check required by the recording instruction

The operator directed that any provision requiring this entry to land before implementation be
reported before code was written. A pattern search across all of `docs/authorizations.md`, together with
full reads of the `Authorization Exercise and Closure` rule and its Amendment 1, AUTH-005, AUTH-006 and
the AUTH-007 entry, found no such requirement; the only match was AUTH-007's own quoted recording
instruction. The "recorded, then implement" sequences in AUTH-005 and AUTH-006 are routes stated in those
entries and are not a general rule. AUTH-001 to AUTH-004 were searched by pattern but not read in full,
and the search covered `docs/authorizations.md` only; it was not an exhaustive sweep of the governance
corpus.

### Lifecycle

AUTH-008 is subject to the `Authorization Exercise and Closure` rule in this register
(`authorizations.md:833` onward). The operator's issuance states that AUTH-008 is exercised and spent on
merge to `main`, which is that rule's default exercise condition (§2). Appending this entry is not a
qualifying exercise. A commit on an implementation branch is not, by itself, a qualifying exercise. A
closure record follows the merge; exercise status is determined under that rule when the time comes and
is not asserted here.

### On `authorizations.md`'s own stated scope

Recorded explicitly, as AUTH-003, AUTH-006 and AUTH-007 recorded it:

1. `authorizations.md`'s introductory text (`authorizations.md:3-5`) describes the register as
   recording authorizations "to edit corpus text". Read strictly, that sentence does not mention
   source code or test files.
2. This entry does **not** determine that the register's subject matter generally encompasses source
   code or tests, and decides nothing about the register's jurisdiction over code.
3. This entry does **not** expand or amend the register's introductory definition, and does not
   depend on it being read broadly.
4. The §39 release, the implementation authorization and the new-file determination are independent
   operator acts; their authority comes from Kevin Brown's own determination, not from this register's
   jurisdiction.
5. Whether future code authorizations generally belong in this register, and under what definitional
   revision, is **not decided here** and remains open (`authorizations.md:837` records the same
   reservation).
6. AUTH-008's validity does not depend on resolving that question.

### Placement

This entry is appended after the final line of the register as it stood at `a910ecb` (line 1441),
so that no existing line moves. Its position after AUTH-007 and its closure record carries no meaning, and
it amends neither.

### AUTH-008 — Closure record

```
Exercise status:        EXERCISED AND SPENT
Landed as:              145993281b70499bd7da8b8d0885dfc15d914771
Pull request:           #9
Exercise recorded at:   2026-10-27 21:20:37 -0400
```

The first qualifying exercise was the merge of PR #9 into `main`, a merge commit made
2026-10-27T21:17:48-04:00 (2026-10-28T01:17:48Z; GitHub reports `mergedAt` 2026-10-28T01:17:48Z). Under
"Authorization Exercise and Closure" §2, that is the first time any part of the authorized act landed on
the authoritative branch. This record was added later; per §4 it documents an exercise that had already
occurred and does not imply AUTH-008 remained operative between the merge and this recording.

Recorded because the merge SHA alone does not identify which reviewed commit was merged:

- Parents of the merge, read from the merge commit object itself and not from GitHub's description:
  exactly two. First parent `a910ecb26fe129c48daa122c554e9a0b8449a4ad`, the prior `main`. Second parent
  `536297420d505a5db9c013dedfb9d41513c5d208`, the PR head the operator approved for merging, landed
  unchanged. The PR carried one commit and no others. The merge was made as a merge commit, not a squash or
  rebase, as the operator's merge approval directed.
- The merge changes exactly three files relative to the prior `main`: `dashboard.html` (modified),
  `docs/authorizations.md` (appended; no existing line changed) and `test_dashboard_escaping.py` (added).
  The merged tree is identical to the approved head's tree, so nothing was added by the merge itself. On
  `main`, `dashboard.html` has SHA-256
  `69087767d85c2858d8a8893d799923dc641f4a965fd7acd95dfd88aa57d403a1` and `test_dashboard_escaping.py` has
  SHA-256 `dfeecbae0ebd6ff0bff502a17e1bcb797fdb35e0799837082f8ae6cf08c455f9`.
- CI: PR run 40613611351 (`pull_request`, head `5362974…`) and push run 40614176428 (the merge commit);
  `test (3.10)`, `test (3.11)` and `test (3.12)` completed with conclusion `success` in both runs. In the
  raw logs of the "Run full suite including property tests" step of each of those six jobs, all five
  `test_dashboard_escaping` methods appear and each is reported `ok`: the CAUTIONARY-stub card, the
  per-field normal-card test, the `modality` and `state` class-attribute breakout tests, and the benign
  visible-text test. No log line in those steps reports a skip, an expected failure, an unexpected success,
  a failure or an error, and each summary is `Ran 133 tests` followed by a bare `OK`. Passing subtests
  print no line of their own, so the logs establish the five methods passed but not how many subtests each
  ran.
- Neither the PR commit nor the merge commit carries a `Co-Authored-By` trailer or a "Generated with" line,
  and the PR body carried none, as the operator's attribution instruction directed.

**Scope exercised.** Relative to the prior `main`, the change to `dashboard.html` is five hunks and
nothing else: ten lines of the `renderGrid()` card template, in both branches (the null-modality card and
the normal card), on which twelve matrix-derived insertions are now wrapped in `esc()`; and one new
function, `esc(v)`, added at the end of the Helpers section, returning `String(v)` with `&`, `<`, `>`,
`"` and `'` replaced by entities. No matrix-derived field is left unwrapped in either card branch. The
new test file asserts, with the hostile string `<img src=x onerror=alert(1)>&"'`, that a CAUTIONARY stub's
`fusion_name` renders as text, that each of `fusion_name`, `signature_ability`, `biome` and `id` does on
the normal card, that a hostile `modality` or `state` cannot leave its class attribute, and that a benign
fixture including "Rhetoric & Legacy" shows the same visible text as before. It imports helper functions
from `test_dashboard_null_modality.py` and does not modify it.

**Excluded surfaces, confirmed untouched by the merge.** In `dashboard.html`, `loadMatrix()`,
`openCase()`, the markup and styles above `loadMatrix()`, and everything from `overlayClick()` to the end of
the script are byte-identical to their text at `a910ecb`; the Helpers section differs only by the added
`esc` function. The merge changes no path among `server.py`, `mythos_sync.py`, `modality_classifier.py`,
`logic_auditor.py`, `console.py`, `fusion_engine/`, `.github/`, `test_engine.py`,
`test_hypothesis_properties.py`, `test_regression_case_001.py`, `test_dashboard_null_modality.py` and
`docs/evidence/`. `openCase()`, the case-file modal, therefore remains unescaped, and the `server.py`
findings recorded in issue #8 are not addressed. `containment_matrix.json` is not tracked by git; its
SHA-256 on the working machine was `3FA4D990C7877B63A5796BF33C43C28A0DC0C66F7C1DF91D0279FFCB50FB86AC`
before the implementation and after the merge. That is a local observation, not repository evidence.

Per §6, this closure does not amend, broaden, narrow, reinterpret, ratify, or supersede AUTH-008's scope.
AUTH-008's grant record, including its original `Status:` line, is unchanged, and the question of the
register's jurisdiction over code remains as the grant record left it. This record authorizes nothing
further, including any AUTH-009, the deferred `openCase()` escaping, or any `server.py` change.

---

## AUTH-009

```
Authorizes:        bounded hardening changes to server.py (sections A-H below) and
                   one new top-level test file, test_server_hardening.py
Target scope:      server.py: production binding; removal of the wildcard CORS
                   header; endpoint-aware Content-Type, Origin, Host and
                   Content-Length validation; a GET/HEAD allowlist; controlled
                   request-validation errors; and one named startup-function
                   extraction, make_server()
                   one new top-level test file under test_*.py discovery
Route:             operator determination (independent act; FE Requirements
                   §39 release, recorded below) -> implement on a dedicated
                   branch in two commits -> verify against the checklist below ->
                   this entry lands in the same PR as the fix -> operator-performed
                   real-browser smoke test from a disposable copy outside the
                   repository -> operator review of the diff and test evidence ->
                   PR merge on the operator's explicit approval -> closure record
Granted by:        Kevin Brown, operator
Granted at:        2026-10-28, in session
Basis:             read-only AUTH-009 pre-issuance assessments run in session on
                   2026-10-28 at `cb946702d3856742f359ffb07dd0d90946ac0d40`, which
                   found `server.py` binding all interfaces (`server.py:80`),
                   answering with a wildcard CORS header (`server.py:29`), accepting
                   POSTs to `/fuse` and `/clear` with no Origin, Host or Content-Type
                   check (`server.py:33-36`, `server.py:55-59`), parsing JSON and
                   integers outside any error handling (`server.py:34-36`), and
                   serving its whole working directory on GET and HEAD; GitHub
                   issue #8, which records the `server.py` findings as backlog and
                   grants nothing; AUTH-007 (`authorizations.md:1316`), whose
                   exclusion of CAUTIONARY persistence in `server.py` this grant
                   preserves; AUTH-008 (`authorizations.md:1530`), whose exclusions
                   left `server.py`, including CORS, Content-Type handling, binding
                   and CSP, held and which is exercised and spent; FE Requirements
                   §39 (`fusion_engine_requirements_v0.1.md:1397`, `:1402`), whose
                   hold is released ONLY for the surfaces named below
Status:            granted; NOT YET EXERCISED — no file within the scope of
                   this authorization has landed on main as of this recording
```

**What actually authorizes this, and what this entry is.** Three operator acts and one record, kept
separate on purpose:

- **Act 1 — the §39 release** is Kevin Brown's own act, stated in his own words below. It removes
  a prohibition and grants nothing.
- **Act 2 — the implementation authorization** is Kevin Brown's own act. It is what permits the
  `server.py` changes.
- **Act 3 — the new-file determination** is Kevin Brown's own act. It is what permits the one new
  test file.
- **This AUTH-009 record** is the archive of those acts. It creates no authority. Per the operator's
  issuance, the acts take effect on issue and implementation may begin before this entry lands; this
  entry lands in the same PR as the fix.

**Issuance record.** The operator's issuance text is quoted below as it stood in session on 2026-10-28,
when the operator adopted it "exactly as presented, subject only to" two additions that are shown in
place. The text was drafted in session and then adopted by the operator, and the operator's issuance
message was not separately preserved outside the repository before this entry was written, so byte-level
identity with the operator's transmission is not independently verifiable from inside the session.
Every `server.py:NNN` citation in this entry is to `server.py` at the baseline `cb94670`, because the
file changes in the same PR and its line numbers move.

### Operator statement

> AUTH-009 — issued by the operator, 2026-10-28. Three separate acts.
>
> Baseline: `main` at `cb946702d3856742f359ffb07dd0d90946ac0d40`. An implementation branch must start from that SHA, or from a later `main` whose `server.py` is identical to it at the git blob level.

### Act 1 — §39 release (operator, verbatim)

> I release the FE §39 "Existing WorldCraft-Visuals code — UNMODIFIED" hold on `server.py`, limited to the changes enumerated in Act 2 and no others. Every other function or section of `server.py`, and all other §39-held code, remain held exactly as recorded. This release removes a prohibition and grants nothing.

### Act 2 — Implementation authorization (operator, verbatim)

> I authorize exactly the following changes to `server.py`.
>
> **A. Binding.** The production server binds to `127.0.0.1:8000`, not all interfaces.
>
> **B. CORS.** Remove `Access-Control-Allow-Origin: *` (`server.py:29`). No other CORS header is introduced. `OPTIONS` behavior is unchanged.
>
> **C. Content-Type.** `POST /fuse` requires media type `application/json` (case-insensitive; parameters such as `charset=utf-8` allowed), else HTTP 415. `POST /clear` requires no Content-Type and must keep accepting the dashboard's bodyless POST.
>
> **D. Origin.** On POST, a present `Origin` must equal exactly `http://localhost:8000` or `http://127.0.0.1:8000`, else HTTP 403. The literal `null` is a foreign Origin. A genuinely absent `Origin` is permitted and is a documented residual risk (local non-browser clients).
>
> **E. Host.** On GET, HEAD and POST, `Host` must equal exactly `localhost:8000` or `127.0.0.1:8000` (case-sensitive). Any other or missing Host gets HTTP 403. This check runs before path, Origin, Content-Type, Content-Length or body handling. The allowlist is a fixed production constant and is not derived from any bound port.
>
> **F. GET/HEAD allowlist.** Only `/dashboard.html` and `/containment_matrix.json` are served, matched on the parsed URL path with the query string removed, so `containment_matrix.json?t=123` keeps working. Everything else returns HTTP 404, including `/`, directory paths, dotfiles, `.git`, source files and docs. No redirect from `/` is introduced. Allowed paths are served by the existing handler behavior.
>
> **G. Request validation** (existing `{"error": …}` body form; existing successful response formats and the existing "Alpha and Beta are required." 400 are preserved). Order of checks: Host → path → Origin → Content-Type → Content-Length → body parsing → field validation.
> - Invalid, non-numeric or negative `Content-Length`: HTTP 400.
> - `Content-Length` above **65,536 bytes**: HTTP 413, decided before the body is read.
> - Absent `Content-Length`: permitted on `/clear` (no body is read); on `/fuse`, treated as an empty body, which fails JSON parsing with HTTP 400.
> - `Content-Length` validation applies to both `/fuse` and `/clear`.
> - Malformed JSON, or a body that is not a JSON object: HTTP 400.
> - `alpha` or `beta` not a string: HTTP 400.
> - `dominance` not convertible by the existing `int()` conversion: HTTP 400. No new range check is added.
>
> **H. Startup-function extraction (named exception, required by the Act 3 test design).** I permit extraction of server startup into one function, `make_server(host='127.0.0.1', port=8000)`, that constructs and returns the bound `HTTPServer` without serving. This extraction is required solely to support process-isolated startup and binding verification. The production `__main__` path calls it without host or port overrides. Conditions:
> 1. The production `__main__` path retains its existing startup behavior, `use_utf8_output()`, and `serve_forever()`, except for the authorized change from all-interface to `127.0.0.1` binding.
> 2. The production default port remains 8000.
> 3. The startup banner and dashboard URL are unchanged.
> 4. No lifecycle, routing, threading, persistence or architecture change is permitted.
> 5. The test confirms production defaults select `127.0.0.1:8000` and the isolated instance uses `127.0.0.1` with an ephemeral port.
> 6. Production Host validation is not weakened for testing. The test client sends the literal `Host: localhost:8000` to the ephemeral-port server and asserts that a Host carrying the ephemeral port is rejected.
>
> This is a specifically named exception, not general refactoring authority. I acknowledge that H's loopback default and the `__main__` call also implement A.
>
> **Exclusions.**
> - CSP, including the existing header, which stays byte-identical.
> - `dashboard.html`.
> - `openCase()` and all AUTH-010 work.
> - `mythos_sync.py`.
> - The resolver, classifier and fusion-engine modules.
> - CAUTIONARY-stub persistence. `server.py:46-53` (fusion generation, `save_to_matrix`, `export_for_web`, the 200 and 500 responses) keeps its behavior, per AUTH-007's exclusion (`authorizations.md:1316`).
> - Matrix format or storage behavior.
> - Existing test files and CI configuration.
> - Threading or server architecture.
> - Unrelated startup or lifecycle behavior.
> - Every other §39 hold.
>
> **Residual risks, accepted and not objectives.** Absent-Origin POSTs from local non-browser clients. Any local process can call the endpoints. A slow client can still block the single-threaded server. `server.py:47` prints raw input to the console.

### Act 3 — New-file determination (operator, verbatim)

> I authorize one new top-level file, `test_server_hardening.py`, under `test_*.py` discovery, using `unittest` and the standard library only. I do not authorize changes to any existing test file, CI configuration or unrelated module. It must fail, and not skip, if its subprocess cannot start.
>
> **Isolation.**
> - Each test server runs in a separate subprocess (`sys.executable`, `PYTHONDONTWRITEBYTECODE=1`) whose working directory is a fresh temporary directory.
> - The repository is made importable through an absolute path without changing the child's isolated working directory.
> - The test verifies that imports and module initialization do not read, write or create production data.
> - The child builds the server with `make_server('127.0.0.1', 0)`, prints its own `socket.getsockname()` as its first line, and then serves. The parent drains the child's remaining output.
> - The test asserts that the working directory is not the repository, both before launch and in the child.
> - The real matrix is never used as a fixture.
> - Every test that exercises `/clear` establishes its own temporary matrix fixture.
> - No test depends on another test having run first.
> - The real matrix's SHA-256, or its absence, is recorded before and after as an additional safeguard, not as a substitute for isolation.
> - Cleanup removes only the temporary directory, and the child is terminated in `tearDown`.
> - Each rejection test seeds its own temporary matrix fixture, sends the rejected request, and asserts that the fixture is byte-identical afterward. No rejection test may rely on execution order or state left by another test.
>
> **Binding.** The test asserts the bound address reported by the child's own socket is `127.0.0.1` with an ephemeral, non-8000 port. It does not bind port 8000. It checks production defaults through the `make_server` signature (`127.0.0.1`, `8000`) and an AST check that `__main__` calls `make_server` without host or port overrides. The AST check fails with a clear message if the expected startup structure changes.
>
> **Required cases.**
> - **Dashboard shapes:** the dashboard's exact `/fuse` and `/clear` requests succeed. Registered names persist to the temporary matrix, and unknown names persist a CAUTIONARY stub.
> - **GET/HEAD:**
>   - `dashboard.html` and `containment_matrix.json?t=123` return 200.
>   - `/`, `/server.py`, `/.hidden`, `/.git/config`, `/secret.txt`, `/docs/…` and `//dashboard.html` return 404.
>   - The `//dashboard.html` case asserts the HTTP 404 outcome only. It does not assert how the path is parsed.
> - **Host:** bad, missing and ephemeral-port Hosts return 403 on GET, HEAD and POST.
> - **Origin:** a foreign Origin and `Origin: null` return 403. An absent Origin is allowed, with the residual risk documented in the test.
> - **Allowlist acceptance:** POST `/fuse` and POST `/clear` succeed with `Origin: http://localhost:8000` and with `Origin: http://127.0.0.1:8000`. GET `/dashboard.html` succeeds with `Host: localhost:8000` and with `Host: 127.0.0.1:8000`. (Amendment 1 — mandatory positive regression tests, using the existing process-isolated harness, disposable matrix fixtures and the production Host/Origin allowlist values; production validation is not weakened to satisfy them.)
> - **Content-Type:** none, `text/plain` and `application/x-www-form-urlencoded` on `/fuse` return 415. `application/json; charset=utf-8` is accepted.
> - **Content-Length:**
>   - `/clear` with no Content-Length succeeds.
>   - `/fuse` with no Content-Length returns 400.
>   - A malformed value returns 400.
>   - A negative value returns 400.
>   - A value above 65,536 returns 413, with the body never read.
> - **JSON and fields:** malformed JSON, a list body, a non-string `alpha` and a non-numeric `dominance` return 400. An empty Alpha or Beta keeps its existing 400.
> - **Headers:** no response carries `Access-Control-Allow-Origin`, the CSP header is still present, and `OPTIONS` returns 501 with no CORS headers.

### Lifecycle, verification and recording (operator, verbatim)

> **Two commits on one dedicated branch and PR.**
>
> **Commit 1 — startup extraction and regression harness.**
> - Implement section H's `make_server()` extraction and create `test_server_hardening.py`.
> - I acknowledge that H's loopback default and the production `__main__` call also implement requirement A at this stage. Do not implement B–G.
> - Run the new regression tests and record the actual results.
> - Binding assertions may already pass at Commit 1. That is expected and must be reported accurately.
> - Demonstrate pre-hardening failures through the remaining security-behavior tests, not through artificial binding failures.
> - Do not alter the tests merely to force a particular failure result.
> - Commit 1 is expected to fail those tests. CI must be green at the PR head (Commit 2), not at Commit 1.
>
> **Commit 2 — remaining hardening.**
> - Implement B–G.
> - Complete any remaining verification of A without unnecessarily modifying already-correct binding behavior.
> - Run the new tests and the existing suite, and show the security-behavior tests that failed at Commit 1 now pass.
> - Confirm CI passes on Python 3.10, 3.11 and 3.12.
>
> The AUTH-009 register entry lands in the same PR.
>
> **Evidence exception for A.** I accept that A has no failing test before its implementation, because section H's extraction introduces loopback binding in Commit 1. This is an acknowledged exception to the pre-fix failure expectation, not a missing test. Evidence for A is:
> 1. The `make_server()` signature defaults to `127.0.0.1` and `8000`.
> 2. The AST check that `__main__` calls the function without host or port overrides.
> 3. The bound-socket assertion from the isolated subprocess, showing `127.0.0.1` and an ephemeral port.
> 4. Diff review confirming production binding changed from all interfaces to loopback only.
>
> Record these results accurately. Do not manufacture a failing binding test.
>
> **Pre-merge real-browser gate (operator-performed).**
> - Run against the PR branch head after Commit 2, from a **disposable copy outside the repository** with a disposable matrix, as in the 10/27 AUTH-007 observation.
> - Never launch it from the repository working tree or against the real matrix.
> - Because the Host allowlist is fixed to port 8000, the disposable server must listen on 8000, so stop any real instance first.
> - Exercise (1) Generate a fusion, (2) Clear Matrix, (3) reload and observe the resulting state, including whether the same-origin POSTs succeed under the new Origin and Host checks.
> - Record the observation in the AUTH-007 browser-verification format, claiming only what was directly observed. The record is an evidence-directory note written on my instruction after the observation. It is not a separate source-code authorization.
>
> **Verification.**
> - All CI suites pass at the PR head.
> - The new tests show the Commit 1 pre-hardening failures and the Commit 2 passes.
> - The real matrix hash is unchanged.
> - The diff touches only `server.py`, `test_server_hardening.py` and `docs/authorizations.md`.
> - `dashboard.html` is unchanged at the git blob level (identical blob hash at baseline and PR head). Committed blob identity is the authoritative comparison, not raw working-tree bytes.
>
> **Recording.**
> - This message is the authorization and takes effect on issue.
> - Before merging, stop and present the diff, the test evidence and the browser observation. Do not merge without my explicit approval.
> - AUTH-009 is exercised and spent on merge to `main`, and a closure record follows.
> - No `Co-Authored-By` trailer and no "Generated with Claude Code" line on AUTH-009 commits or PRs.
> - This issuance does not decide the register's jurisdiction over code authorizations, which remains open as AUTH-007 and AUTH-008 recorded.
> - AUTH-010 remains separate and unauthorized.

### Amendments and issuance (operator, verbatim)

> I adopt the complete text exactly as presented, subject only to the two additions below, which are incorporated into the issued authorization.
>
> Amendment 1 — Positive Allowlist Acceptance Tests. Under Act 3, Required cases, immediately after the existing Origin test requirement, add: "Allowlist acceptance: POST `/fuse` and POST `/clear` succeed with `Origin: http://localhost:8000` and with `Origin: http://127.0.0.1:8000`. GET `/dashboard.html` succeeds with `Host: localhost:8000` and with `Host: 127.0.0.1:8000`." These are mandatory positive regression tests. They must use the existing process-isolated test harness, disposable matrix fixtures, and production Host/Origin allowlist values. Do not weaken production validation to satisfy these tests.
>
> Amendment 2 — CSP Preservation. Under Act 2, Exclusions, restore the explicit wording: "CSP, including the existing header, which stays byte-identical." No CSP changes are authorized.
>
> I APPROVE, ADOPT, AND ISSUE AUTH-009 IN FULL, incorporating the two amendments above. [...] AUTH-009 takes effect upon this issuance. Proceed with the authorized implementation on a dedicated branch, following the required two-commit sequence. Create the AUTH-009 register entry within the authorized pull request. Do not expand scope, alter unrelated files, or modify the real matrix. After Commit 2, complete the authorized automated verification and prepare the pull request. Present the diff, Commit 1 failure evidence, Commit 2 passing results, CI status, and matrix-integrity evidence. STOP before merging. The browser smoke test is an operator-performed pre-merge gate. Do not claim it has been completed or independently approved. Await my browser observation and explicit merge approval.
>
> AUTH-009 IS ISSUED. AUTH-010 REMAINS UNAUTHORIZED.

### Supplemental authorization — `finish()` (operator, verbatim)

Issued by the operator in session on 2026-10-28, after review of the `finish()` override introduced in
the PR's second commit. It was issued as a separate act, after AUTH-009's original issuance.

> I accept the `finish()` review findings. I adopt the total-deadline correction and decline the removal alternative.
>
> **Supplemental authorization — `finish()` (operator).** I authorize, as a named lifecycle exception to the "Unrelated startup or lifecycle behavior" exclusion in AUTH-009 Act 2, exactly one `finish()` override in `MythosHandler` in `server.py`, and no other change. For POST requests only, it does the following, in order:
>
> 1. Half-closes the connection with `shutdown(SHUT_WR)`.
> 2. Discards at most 65,536 bytes received, under a total elapsed-time bound of 0.5 seconds measured with a monotonic deadline.
> 3. Ignores `OSError`.
> 4. Calls `super().finish()`.
>
> It parses nothing from the discarded bytes and changes no check order. It adds no threading, keep-alive, timeout or connection handling elsewhere. No test change is authorized or required by this supplement.
>
> **Corrective commit.** I authorize one additional commit on `fix/auth-009-server-hardening`, containing only:
>
> - The total-deadline diff to `finish()`, exactly as presented in the review.
> - The replacement of Implementation note 3, using the wording presented in the review.
> - This supplemental authorization block, added after the "Amendments and issuance" section of the AUTH-009 register entry.
>
> Do not change any other file or any other part of the register.
>
> **Verification.**
>
> - Run `test_server_hardening.py` three times and the full suite once.
> - Confirm the real matrix hash is unchanged.
> - Confirm `dashboard.html`'s blob hash matches the baseline.
> - Push, and report CI on Python 3.10, 3.11 and 3.12.
>
> Make the commit without attribution trailers.
>
> The idle-client wait of up to 0.5 seconds and the absence of a test that catches the TCP-reset defect are recorded residuals. They are not objectives.
>
> **Stop.** Do not merge. Merge approval follows my browser-gate observations. AUTH-010 remains unauthorized.

This supplement is archived as received in session; as with the original issuance, byte-level identity
with the operator's transmission is not independently verifiable from inside the session.

### Implementation notes (recorded at landing; not part of the operator's issuance)

These notes record how the authorized text was implemented where the issuance left a mechanism open, and
one defect found during verification. They add no scope. The operator reviews them with the diff.

1. **F matches the raw request-line target.** `_path_allowed()` reads the target from `self.requestline`
   and applies `urlsplit()` to it, then compares the parsed path, which excludes the query string, to the
   allowlist. It does not use `self.path` because `BaseHTTPRequestHandler.parse_request` rewrites a
   leading `//` to `/` in `self.path` before the handler runs (CPython gh-87389); that rewrite is present
   in the standard library source of the Python 3.12.10 used for development, and whether the other
   supported versions carry it was not checked. Matching `self.path` would therefore let
   `//dashboard.html` be served as `/dashboard.html` on some versions and return 404 on others.
   `urlsplit('//dashboard.html')` reads the leading `//` as a network location, so its path is empty and
   is not on the allowlist, which gives the required 404 whichever way the interpreter treats the prefix.
   `containment_matrix.json?t=123` still parses to `/containment_matrix.json`. The test asserts the 404
   outcome only, as the issuance directs.
2. **`_respond()` suppresses the body on HEAD.** With E and F, HEAD requests can reach `_respond()` (a
   403 for a bad Host, a 404 for an unapproved path). A HEAD response must not carry a body, and
   `_respond()` previously always wrote one. The change is one condition, `if self.command != 'HEAD'`,
   around the existing write; `Content-Length` and every header are unchanged. GET and POST bodies are
   untouched. Allowed files are served by the inherited `do_HEAD`, which already sends no body.
3. **A defect found in verification, repaired by a named lifecycle exception.** With B-G in place,
   `POST /fuse` rejected before its body was read failed intermittently on the development machine
   (Windows) with `ConnectionAbortedError` (10053): closing a socket that holds unread request bytes sends
   a TCP reset that can destroy the response. Measured outside the repository, without the repair 7 to 35%
   of such requests failed and with it 0 of 450 did. The repair is the `finish()` override authorized by
   the supplemental authorization above. It is not covered by Act 2, and the committed tests do not
   reliably detect its absence.
4. **Smaller choices.** The `else` branch of `do_POST` that returned 404 became unreachable once the path
   check moved ahead of Origin validation, so it was removed. The new error bodies use the existing
   `{"error": …}` form with messages the issuance did not specify. `Content-Length` is stripped of
   surrounding whitespace, then must be ASCII digits; a value of more than 18 significant digits is
   treated as oversize (413) without being converted to an integer.

### Lifecycle

AUTH-009 is subject to the `Authorization Exercise and Closure` rule in this register
(`authorizations.md:833` onward). The operator's issuance states that AUTH-009 is exercised and spent on
merge to `main`, which is that rule's default exercise condition (§2). Appending this entry is not a
qualifying exercise. A commit on an implementation branch is not, by itself, a qualifying exercise. A
closure record follows the merge; exercise status is determined under that rule when the time comes and
is not asserted here.

### On `authorizations.md`'s own stated scope

Recorded explicitly, as AUTH-003, AUTH-006, AUTH-007 and AUTH-008 recorded it:

1. `authorizations.md`'s introductory text (`authorizations.md:3-5`) describes the register as
   recording authorizations "to edit corpus text". Read strictly, that sentence does not mention
   source code or test files.
2. This entry does **not** determine that the register's subject matter generally encompasses source
   code or tests, and decides nothing about the register's jurisdiction over code.
3. This entry does **not** expand or amend the register's introductory definition, and does not
   depend on it being read broadly.
4. The §39 release, the implementation authorization and the new-file determination are independent
   operator acts; their authority comes from Kevin Brown's own determination, not from this register's
   jurisdiction.
5. Whether future code authorizations generally belong in this register, and under what definitional
   revision, is **not decided here** and remains open (`authorizations.md:837` records the same
   reservation).
6. AUTH-009's validity does not depend on resolving that question.

### Placement

This entry is appended after the final line of the register as it stood at `cb94670` (line 1658),
so that no existing line moves. Its position after AUTH-008 and its closure record carries no meaning, and
it amends neither.

### AUTH-009 — Closure record

```
Exercise status:        EXERCISED AND SPENT
Landed as:              ca5c6cb1fcef09051c394f4bf2ec690954643c18
Pull request:           #10
Exercise recorded at:   2026-10-28 16:45:03 -0400
```

The first qualifying exercise was the merge of PR #10 into `main`, a merge commit made
2026-10-28T16:42:06-04:00 (2026-10-28T20:42:06Z; GitHub reports `mergedAt` 2026-10-28T20:42:07Z). Under
"Authorization Exercise and Closure" §2, that is the first time any part of the authorized act landed on
the authoritative branch. This record was added later; per §4 it documents an exercise that had already
occurred and does not imply AUTH-009 remained operative between the merge and this recording.

Recorded because the merge SHA alone does not identify which reviewed commits were merged:

- Parents of the merge, read from the merge commit object itself and not from GitHub's description:
  exactly two. First parent `cb946702d3856742f359ffb07dd0d90946ac0d40`, the prior `main`. Second parent
  `b68363d5c55f96c5bdfead3510a641fed2c2e5c8`, the PR head the operator approved for merging, landed
  unchanged. The merged tree (`bb8fbb50769e247258cbe737c21e812bd434fc19`) is identical to the approved
  head's tree, so nothing was added by the merge itself. The PR carried three commits and no others:
  `1973f57` (commit 1, the `make_server()` extraction and the regression harness), `daa39c2` (commit 2,
  changes B-G and the register entry) and `b68363d` (the corrective commit under the operator's
  supplemental authorization for `finish()`). The merge was made as a merge commit, not a squash or
  rebase, as AUTH-007 and AUTH-008 were.
- The merge changes exactly three files relative to the prior `main`: `server.py` (modified),
  `docs/authorizations.md` (appended; no existing line changed, and the register's first 1658 lines are
  byte-identical to the prior `main`) and `test_server_hardening.py` (added). On `main`, `server.py` has
  SHA-256 `a34f8c7c061a11125be62e29a105015d83f93c805b018258dc6223009e630bf5` and
  `test_server_hardening.py` has SHA-256 `e3903268ae9dec00bfc3cc6d3ce227c52fbcc828d28e2944df9c8deff12a0e15`.
- CI: PR run 40755704170 (`pull_request`, head `daa39c2`), PR run 40758343352 (`pull_request`, head
  `b68363d`, the approved head) and push run 40765618161 (the merge commit); `test (3.10)`, `test (3.11)`
  and `test (3.12)` completed with conclusion `success` in the approved-head and merge-commit runs. In the
  raw logs of the full-suite step of each of those six jobs, all 43 `test_server_hardening` methods are
  reported `ok`, no log line reports a failure or an error, and each summary is `Ran 176 tests`. Passing
  subtests print no line of their own, so the logs establish that the 43 methods passed but not how many
  subtests each ran.
- None of the three PR commits, and not the merge commit, carries a `Co-Authored-By` trailer or a
  "Generated with" line, and the PR body carried none, as the operator's attribution instruction directed.

**Scope exercised.** Relative to the prior `main`, `server.py` now binds `127.0.0.1` by default through
the new `make_server(host='127.0.0.1', port=8000)` (section H, with A), which the production `__main__`
calls without overrides; no longer sends `Access-Control-Allow-Origin` (B); requires `application/json`
on `POST /fuse` (C); checks a present `Origin` against two exact values on POST (D); checks `Host`
against two exact values on GET, HEAD and POST (E); serves only `/dashboard.html` and
`/containment_matrix.json` on GET and HEAD, matched on the raw request-line target with the query string
removed (F); and returns controlled 400 and 413 errors for bad `Content-Length`, JSON and fields, with a
65,536-byte cap (G). It also carries the `finish()` override, authorized by the supplemental authorization
recorded in the AUTH-009 grant entry, which half-closes a POST connection and drains at most 65,536 bytes
under a total 0.5-second monotonic deadline. The new test file runs the server in a separate subprocess with
an isolated temporary working directory on an ephemeral port and asserts the behaviors above, including
the positive Origin and Host allowlist cases of Amendment 1.

**Excluded surfaces, confirmed untouched by the merge.** The merge changes no path other than the three
above. `dashboard.html` has the same git blob (`b1e8202bae330f9f9e76b0e988383598b4f40f3a`) on `main` as at
`cb94670`. The Content-Security-Policy header lines of `server.py` and the fusion-generation and
persistence block (from the `try:` through the 500 response) are identical to their text at `cb94670`,
compared programmatically. No path among `mythos_sync.py`, `modality_classifier.py`, `logic_auditor.py`,
`console.py`, `fusion_engine/`, `.github/`, `test_engine.py`, `test_hypothesis_properties.py`,
`test_regression_case_001.py`, `test_dashboard_null_modality.py`, `test_dashboard_escaping.py` or
`docs/evidence/` changed. `openCase()` therefore remains unescaped (AUTH-010 is not authorized), and
CAUTIONARY persistence in `server.py` is unchanged. `containment_matrix.json` is not tracked by git; its
SHA-256 on the working machine was `3FA4D990C7877B63A5796BF33C43C28A0DC0C66F7C1DF91D0279FFCB50FB86AC`
before the implementation, at each check made during verification and the browser gate, and after the merge. That is a
local observation, not repository evidence.

**Operator-performed browser gate.** The operator performed the real-browser gate on 2026-10-28 in
Chrome 156 on Windows against the approved head `b68363d`, served from a disposable copy outside the
repository with a disposable matrix. The operator reported what is listed in the evidence-directory note
`BROWSER_VERIFICATION_AUTH_009_20261028T164308-0400\BROWSER_VERIFICATION_OBSERVATION_NOTE_AUTH_009_20261028T164308-0400.txt`
(6946 bytes, SHA-256 `FBDEE823DE02B45E3A0F8BFF5BA45AC87D6D6356FB6CF6203F87FBCC391E4C0D`), which claims only those reports: CAUTIONARY cards for misspelled names that open nothing; `POST /fuse` returning
200 with `Origin: http://localhost:8000`, `Host: localhost:8000` and `Sec-Fetch-Site: same-origin` and the
Content-Security-Policy header; the case-file modal opening for a HIGH CONCEPT card; the matrix fetch
returning 200; Clear Matrix removing all cards, with the following matrix fetch erroring and new cards
numbered from `MSF-001`; and a successful generate after Clear. The operator did not perform the
`127.0.0.1:8000` generation or the browser check that `/` returns 404; those behaviors are covered by the
automated tests only and are not claimed as browser-verified.
**Recorded residuals.** Per the operator's issuance and supplemental authorization, these are accepted
and are not objectives: POSTs with no `Origin` header from local non-browser clients are allowed; any
local process can call the endpoints; a slow client can still block the single-threaded server; the
server prints raw request text to the console; a client that holds its connection open after a POST
response can delay the next request by up to 0.5 seconds; and no committed test reliably detects the
absence of the `finish()` repair (in a scratch copy with the drain disabled, the committed tests passed in
five of five runs).

Per §6, this closure does not amend, broaden, narrow, reinterpret, ratify, or supersede AUTH-009's scope.
AUTH-009's grant record, including its original `Status:` line, the supplemental authorization and the
Implementation notes, is unchanged, and the question of the register's jurisdiction over code remains as
the grant record left it. This record authorizes nothing further, including AUTH-010, the deferred
`openCase()` escaping, or any other `server.py` change.

---

## AUTH-011

```
Authorizes:        new, additive files implementing a Phase 1 authored synthesis-card
                   system: a data schema and loader, a minimal C5 assembler, a minimal C6
                   renderer (text card, JSON card, one descriptor-only image prompt, leak
                   check), a style allowlist, a demo command, authored character and pair
                   data, operator-approved golden snapshots, and new automated tests
Target scope:      new files only, under one new top-level package `fusion_synthesis/`;
                   one append-only entry in docs/authorizations.md. Minor filename/module-
                   boundary adjustments within this functional scope are permitted;
                   expansion of responsibility beyond it is not
Route:             operator authorization (direct act; new-file implementation; no
                   existing-code hold requires release) -> implement on a dedicated branch
                   -> LOCAL PREPARATION of card content (uncommitted) -> OPERATOR CONTENT
                   APPROVAL -> commits (two) -> verify -> register entry in the same PR ->
                   operator review -> merge on explicit approval -> closure record
Granted by:        Kevin Brown, operator
Granted at:        2026-10-28, in session
Basis:             FE Requirements v0.1 §3, §5, §7, §8, §12, §13, §18, INV-14, INV-16,
                   INV-18; ADR-001 AD-1 and §2 (C5, C6)
                   (`adr_001_fusion_engine_architecture_reconciliation.md:33`,
                   `adr_001_fusion_engine_architecture_reconciliation.md:49-51`);
                   AUTH-004 (`authorizations.md:583-603`), whose exclusions named C4/C5/C6
                   and real registry ingestion; Ruling 001 Invariant 3 and §7.6
                   (`ruling_001_canonicalization_policy.md:46-55`,
                   `ruling_001_canonicalization_policy.md:374-378`), respected
                   because every emergent mechanic is operator-authored; the operator's
                   2026-10-28 decisions on the first synthesis slice
Status:            granted; NOT YET EXERCISED — no file within the scope of this
                   authorization has landed on main as of this recording
```

**What actually authorizes this, and what this entry is.** One operator authorization and one
record, kept separate on purpose:

- **The authorization** is Kevin Brown's own act, stated in his own words below (§§1-10 as amended).
  It releases no FE §39 hold, because no existing file other than this register is modified.
- **This AUTH-011 record** is the archive of that act. It creates no authority. Per the operator's
  issuance, the authorization takes effect on issue and implementation began before this entry
  landed; this entry lands in the same PR as the implementation.

AUTH-010 is reserved by the operator for the `openCase()` escaping work. It is not authorized and not
recorded here, and the numbering skips it deliberately.

**Issuance record.** The authoritative text is the corrected AUTH-011 draft, §§1-10, as amended by the
six binding amendments below. The draft was prepared in session and adopted by the operator; the
operator's issuance message was not separately preserved outside the repository before this entry was
written, so byte-level identity with the operator's transmission is not independently verifiable from
inside the session. The operator directed that this entry record the amendments together with the
corrected draft text.

### Operator statement

> **AUTH-011 — issued by the operator, 2026-10-28.** I authorize exactly the following. No FE §39 hold is released, because no existing file other than the register is modified.

### 1. Files (all new)

> ```
> fusion_synthesis/__init__.py
> fusion_synthesis/schema.py          dataclasses + strict validation of all three data shapes
> fusion_synthesis/loader.py          globs data/, validates, builds fusion_engine Sources
> fusion_synthesis/assemble.py        C5-min: runs fusion_engine.pipeline.run_slice, assembles the card
> fusion_synthesis/render.py          C6-min: composed paragraph, text and JSON card, the image prompt,
>                                     the prompt-length check and the leak check
> fusion_synthesis/demo.py            demo command
> fusion_synthesis/data/style_allowlist.json
> fusion_synthesis/data/characters/<slug>.json
> fusion_synthesis/data/pairs/<slug_a>__<slug_b>.json
> fusion_synthesis/data/golden/<slug_a>__<slug_b>.txt and .json
> fusion_synthesis/tests/__init__.py   and ten test files (§6)
> ```
> - **Imports:** the package may import only `fusion_engine` public modules (types, C1, C2, C3, pipeline) and the standard library. `fusion_engine/` is not edited and does not import this package.
> - **Register:** `docs/authorizations.md` receives one append-only entry.

### 2. Data shapes (JSON, UTF-8, LF; unknown keys rejected)

> **Character card**
> ```
> schema               "fusion-synthesis-character/1"
> name                 must equal a CHARACTER_REGISTRY key (test, §6)
> epistemic_status     "FICTIONAL" (the only accepted value; applied to every property)
> properties[]         id (prefixed "<slug>."), name, description,
>                      contribution_type, architectural_placement   (FE enum names),
>                      is_hard_limitation, is_prohibition, activation_condition|null
>                      {variable, comparator in ==,>,<,>=,<=, value as a number}
> visual_traits[]      id, slot (one of the 7 slots), descriptor (name-free), derives_from[]
> proper_nouns[]       every character-specific proper noun (costume, weapon, partner, place,
>                      franchise): denylist input
> exclusion_candidates[]   item, reason
> ```
>
> **Pair card**
> ```
> schema               "fusion-synthesis-pair/1"
> a, b                 character names; their order fixes the A / B labels
> dominance            50 (the only accepted value)
> fusion_name, concept (one sentence)
> prompt_max_chars     optional integer 200-2000 (§3)
> interaction          id, description, dependency_ids[], provenance
>                      (DEFENSIBLY_DERIVED | INVENTED_BRIDGE only), is_disclosed_modification
> emergent_ability     id, name, description, direct_ancestor_ids[], contribution_type,
>                      architectural_placement, limitations[] (at least 1), activation|null
> trait_outcomes[]     one entry per property of A and B: property_id,
>                      outcome (inherited | transformed | complementary | not_carried),
>                      result_text, reason (required for not_carried)
> exclusions[]         item, source (A | B), reason
> visual               subject, slots{build, face, hair, clothing, palette, signature_element,
>                      ability_manifestation}, setting, mood, lighting, style,
>                      parameters (Midjourney syntax, validated)
> ```
>
> **Visual trait record** (every prompt-contributing descriptor):
> ```
> descriptor     name-free text
> origin         "A" | "B" | "transformed" | "new"
> parent_ids[]   A/B/transformed: source visual-trait ids. new: [the emergent ability id]
> design_delta   required if transformed: {changed: form|material|color|scale|structure|
>                function|placement, from, to}
> ```
> - **A or B traits:** the descriptor must equal the parent's descriptor verbatim, so provenance is checkable.
> - **Transformed traits:** must change the design (§6, visual test).
> - **Single interaction:** `run_slice` takes exactly one interaction and one emergent property, so a pair has one emergent ability.
>
> **Style allowlist** (`data/style_allowlist.json`)
> ```
> schema   "fusion-synthesis-style-allowlist/1"
> terms[]  generic art, photography and medium terms only
> ```
> - **Structural validation:**
>   - The file is required. A missing file is an error and is never treated as empty.
>   - Unknown keys are rejected.
>   - Each term must be a string of 1-40 characters (letters, digits, spaces and hyphens only, with no leading or trailing space) and unique case-insensitively.
> - **Denylist precedence (load-time):** every term is checked against the union denylist of all loaded cards (parent names and their tokens, property, ability and emergent names, `proper_nouns`). A term sharing any token with any denylist entry is a validation failure (exit 2) naming the term, the entry and the source card.
> - **Content:** machine checks cannot judge "generic". The content restriction (no character, franchise, ability, costume or place names, or other character-specific proper nouns) is enforced by the operator's approval (§5) and by the cross-checks above.
>
> **Constraints from the existing engine:**
> - **One interaction per pair.** `run_slice` takes exactly one interaction and one emergent property.
> - **Pair-scoped ids.** Interaction and emergent ids share the ledger namespace with property ids, so they must be pair-scoped (for example `<slug_a>__<slug_b>.<name>`). Property ids are character-prefixed so two sources never collide.
> - **Narrow compatibility check.** C3 evaluates only numeric activation-condition contradictions. A card therefore shows its compatibility status plus how many activation conditions were evaluated, and never implies a broader check.

### 3. Required card output

> The card record contains:
> - fusion name, sources, concept, and dominance shown as "50/50 (fixed in Phase 1; not applied as a weighting)";
> - the seven appearance slots and a composed paragraph, built deterministically from descriptors only and therefore name-free;
> - a visual-provenance table: slot, descriptor, origin, parent (with the parent character's name). Names appear here and nowhere in the prompt;
> - inherited, transformed, complementary and not-carried traits with source and provenance;
> - the emergent ability with its governing rule, provenance, ancestors and limitations;
> - exclusions, the compatibility status with its evaluated-condition count, and the ledger ancestry;
> - the image prompt, the prompt length against the ceiling, and the leak-check status.
>
> **Image prompt:** exactly one, built only from descriptors, in this order: subject, then the seven slot descriptors in fixed order (build, face, hair, clothing, palette, signature element, ability manifestation), then setting, mood, lighting, style, then parameters. Components are comma-separated, with parameters appended after one space. **There is no second prompt format and no name-including variant, with no flag, option or field.**
>
> **Prompt length ceiling:**
> - **Default and override:** the default is `DEFAULT_PROMPT_MAX_CHARS = 900`, defined once in `render.py` and documented there. A pair may override it with `prompt_max_chars` (200-2000), and the effective ceiling is printed on the card.
> - **Justification:** the default is a project convention sized for 12 descriptors (the subject, seven slots, and four scene fields) at about 65 characters each, plus separators and parameters. It is not a Midjourney specification, and no provider limit has been verified.
> - **Validation:** length is checked explicitly. If it is exceeded, the run exits 2 and reports the measured length, the ceiling and each component's length. No prompt is printed.
> - **No truncation:** descriptors are never truncated, dropped or reordered, and all seven slots and every required component must be present and non-empty.
> - **Determinism:** unchanged.
>
> **Leak-check claim:** a passing leak check establishes only that the prompt, the descriptors and the composed paragraph pass the implemented detector (§6, test 5). It is not a guarantee that no recognizable proper noun, character reference or franchise reference is present. Descriptive phrasing that evokes a character without naming it is outside what the detector can see. The operator's review of each rendered card remains the acceptance gate. The demo prints the status as `LEAK CHECK (implemented detector): PASS`.

### 4. Demo command and output

> ```
> python -m fusion_synthesis.demo                  all authored pairs, in file-name order
> python -m fusion_synthesis.demo "<A>" "<B>"      one card (names exact, in authored order)
>     --json                                       the JSON card
>     --prompt                                     only the image prompt line
> ```
>
> **Text layout, in order:**
> ```
> <fusion name>   (<A> x <B>)   dominance: 50/50 (fixed; not applied)
> CONCEPT
> APPEARANCE         <slot>: <descriptor> (x7) + composed paragraph
> VISUAL PROVENANCE  <slot> | <descriptor> | <origin> | <parent id (parent character)>
> TRAITS             inherited / transformed / complementary / not carried (source, provenance)
> EMERGENT ABILITY   name, description, governing rule + provenance, ancestors, limitations
> EXCLUSIONS
> COMPATIBILITY      <C3 status> (<n> activation conditions evaluated)
> ANCESTRY
> IMAGE PROMPT       <one line, copy-paste>   (<length> / <ceiling> characters)
> LEAK CHECK (implemented detector): PASS
> ```
> - **Multi-card run:** ends with `N cards, 0 leaks`.
> - **Exit codes:** 0 for success.
>   - 2 for invalid data, an unknown pair, an invalid style allowlist, or a prompt over its ceiling.
>   - 3 for a detected leak.
> - **Fail-closed on a leak:**
>   - The offending tokens are reported and no image prompt is printed for that card.
>   - In JSON mode the card's `image_prompt` is `null` and `leak_check` lists the tokens.
>   - In a multi-card run, passing cards print normally and the run exits 3 if any card failed.
> - **Determinism:** no clock, random or network, with UTF-8 and LF output, so repeated runs are byte-identical.

### 5. Content approval sequence

> Three stages are distinct, and no stage may be skipped.
>
> - **Stage A — local preparation (uncommitted, unpushed).**
>   - After issuance I implement the code and tests on the dedicated branch. I draft the card data and the style allowlist locally, render every card with the demo, and run the tests.
>   - Revision at this stage is free.
>   - Nothing under `fusion_synthesis/data/` is staged, committed or pushed during this stage.
> - **Stage B — operator content approval.**
>   - I present, per pair, the rendered text card, the JSON card, the image prompt, the length and leak status, and the test results. I also present the full style allowlist contents.
>   - I record the SHA-256 of each rendered golden snapshot in the approval request.
>   - You approve, or request revisions, per pair and for the allowlist. Revisions return to Stage A. Approval covers the exact rendered bytes.
> - **Stage C — commits.**
>   - Only approved content and golden snapshots are committed. Before each commit I verify that the bytes to be committed hash to the approved SHA-256 values.
>   - Any later change to approved data or goldens needs re-approval.
>
> Both commits follow A → B → C. Commit 2's fifth pair has its own Stage A and B.

### 6. Tests (new, `fusion_synthesis/tests/`, stdlib `unittest`, discovered by the existing CI command)

> 1. **`test_schema_loader`:** valid cards load; each malformed case is rejected clearly (bad enum, bad origin label, unknown parent id, duplicate or colliding id, `dominance` ≠ 50, missing slot, bad `prompt_max_chars`). The loader discovers cards by glob only.
> 2. **`test_assembly`:** every pair runs C1→C2→C3. The emergent provenance is read from the ledger, limitations propagate, and every property appears exactly once in `trait_outcomes`. INV-19 holds, and the compatibility line reports the evaluated-condition count.
> 3. **`test_visual`:** all seven slots are present, and every trait has a descriptor, an origin in {A, B, transformed, new} and resolving parents. A and B descriptors equal their parent's. `new` traits parent to the emergent ability.
>    - **Transformed traits** must pass these structural checks: the descriptor differs from its parent's, a valid `design_delta` is recorded, `from` and `to` differ, and the `to` value appears in the descriptor.
>    - **No similarity metric:** there is no overlap threshold and no similarity measure of any kind.
>    - **What it proves:** these checks establish structural consistency, not artistic originality. The operator's review of the rendered card is the acceptance gate for whether the transformation is visually meaningful.
> 4. **`test_prompt`:** exact component order; built only from descriptors (mutating names and non-descriptor fields leaves the prompt unchanged); parameter syntax.
>    - **Length:** at-ceiling passes and over-ceiling fails with the §3 message. The override is honored and out-of-range overrides are rejected.
>    - **No truncation:** all descriptors survive verbatim and no truncation occurs.
>    - **Single format:** there is exactly one prompt field.
> 5. **`test_name_leak`:**
>    - **Detector:** denylist matching on the full name phrase and on tokens of at least 2 characters. Tokens come from both parents' names, every property, ability and emergent name, and each `proper_nouns` list. A fixed stop-word list defined once in `schema.py` is skipped for token matching. A capitalized-word heuristic runs on the prompt and descriptors, with its skip list limited to the style allowlist; the composed paragraph is checked against the denylist only.
>    - **Subjects checked:** the prompt, every descriptor and the paragraph.
>    - **Negative controls:** injecting each leak class makes the detector fail, so the test can fail.
>    - **Fail-closed:** a detected leak gives exit 3, tokens reported and no prompt printed.
>    - **Claim wording:** the pass wording is asserted to be the §3 wording.
> 6. **`test_style_allowlist`:**
>    1. An approved generic style term passes the capitalization heuristic.
>    2. A non-allowlisted capitalized term is still detected.
>    3. An allowlisted term matching any denylist entry causes validation failure.
>    4. Adding a term to the allowlist cannot bypass the denylist. A parent name added to the allowlist is rejected at load, and when forced past the loader in the test harness the detector still flags it (denylist precedence).
>    5. Invalid allowlist data is rejected with a clear error: wrong schema, unknown key, non-string, empty, duplicate, bad characters, over-length, or a missing file.
> 7. **`test_registry_binding`:** each card `name` is a `CHARACTER_REGISTRY` key, and the registry modality is not LEGACY (which excludes real people). It also checks that no allowlist term shares a token with a registry key.
>    - **Registry-binding exception:** this file, and only this file, may read `modality_classifier.py` as text and parse it with Python's `ast` module. This is solely to extract `CHARACTER_REGISTRY`'s keys and modality values by `ast.literal_eval`, for read-only structural validation.
>    - **Prohibitions:** it must not import, execute, compile, `exec`/`eval`, or load that module through `importlib`, `runpy` or `__import__`, and it must not open it for writing.
>    - **Failure mode:** if the registry stops being a pure literal, the test fails with a clear error and never skips.
> 8. **`test_golden_determinism`:** two runs are byte-identical, and each pair's text and JSON equal its operator-approved golden.
> 9. **`test_demo`:** command variants, output sections, and exit codes 0, 2 and 3.
> 10. **`test_boundaries`:** an AST scan of every `.py` file in the package and tests.
>    - **Legacy modules:** no import by any mechanism of `logic_auditor`, `modality_classifier`, `mythos_sync` or `server`, anywhere, including `test_registry_binding.py`.
>    - **Registry names:** the literal `modality_classifier.py` and the identifier `CHARACTER_REGISTRY` are permitted only in `test_registry_binding.py`. `POWER_REGISTRY` and other registry names are forbidden everywhere.
>    - **Dynamic loading:** in `test_registry_binding.py` it additionally forbids `exec`, `eval`, `compile`, `importlib`, `runpy`, `__import__` and write-mode `open`.
>    - **No runtime model:** no `random`, `socket`, `http`, `urllib` or `subprocess` anywhere.
>    - **Names in code:** no `.py` file contains an authored character or ability name.
>    - **Negative controls:** the scanner flags synthetic sources for every rule, including `import modality_classifier` placed inside a file that has the registry-binding exception.

### 7. Reusability criterion

> **AUTH-011 succeeds only if both hold.**
> 1. **The four authored cards are produced correctly.** The pairs are Maka × Vash, Re-l Mayer × Maka, Kino × Vash and James Bond × Kino. "Correctly" means the demo exits 0, every test passes, and each output equals its operator-approved golden snapshot.
> 2. **The fifth pairing, The Medicine Seller × Re-l Mayer, is added by authoring data only.** The synthesis code and tests do not change, and the new card passes every test, including the name-leak test.
>
> **Demonstration:** Commit 2 is a separate commit containing only paths under `fusion_synthesis/data/`.
> - `git diff --name-status <commit1> <commit2>` must list only added files there (the Medicine Seller character card, the pair card, the goldens), plus a modification of `style_allowlist.json` only if the fifth card's style terms require it, with that modification approved in Stage B.
> - There are zero changed `.py` files and no test edit.
> - The demo and the full suite are run at Commit 1 and again at Commit 2, and both pass.
>
> If the fifth pair needs any code or test change, the criterion has failed. That is reported as a finding and needs a new authorization. It is not silently patched.

### 8. Scope statement

> Phase 1 produces authored cards only. A person authors each pair's emergent ability, so Phase 1 does not make the engine general. There is no runtime model call and no dashboard integration. Whether a model may draft emergent mechanics at runtime is a separate later decision.
>
> Phase 1 is a reusable system for authored pairings. It is not a general-purpose fusion engine, and it makes no claim of automatic emergence derivation or arbitrary-input synthesis. It also does not claim ADR-001 Seam 1 conformance.

### 9. Exclusions (this authorization does NOT authorize)

> - Any edit to an existing file except the append-only register entry. This includes `fusion_engine/` (including its `__init__.py` docstring, whose C5/C6 statement becomes stale and is recorded as a known consequence), the registries, `mythos_sync.py`, `server.py`, `dashboard.html`, `logic_auditor.py`, `modality_classifier.py`, CI config, existing tests, and README.
> - Any dashboard, server or legacy-engine integration, and any persistence into `containment_matrix.json`. Phase 2 waits for AUTH-010.
> - **AUTH-010** (`openCase()` escaping), which remains unauthorized.
> - Any runtime model, network or provider call, image generation, or any name-including prompt variant.
> - Any dominance other than 50/50.
> - Real-person or biological inheritance, and ability-only, location or power-system modes.
> - C4, resource accounting, automatic emergence derivation, and any ruling, gap or successor-contract work.
> - Any use of the style allowlist to permit character-specific references in prompts, or to bypass or weaken any denylist check.
> - Any dependency of any other file on `modality_classifier.py`, beyond the single exception in §6, test 7.

### 10. Lifecycle, verification and recording

> - **Branch and commits:** a dedicated branch with two commits.
>   - **Commit 1:** the code, schema, tests, style allowlist, the four pairs' approved data and goldens, and the register entry.
>   - **Commit 2:** the data-only fifth pair (§7).
>   - No commit occurs before the §5 approvals for its content.
> - **Verification:**
>   - **Scope:** the diff matches §1. Untouched files keep their baseline git blob hashes.
>   - **CI:** all suites pass on Python 3.10, 3.11 and 3.12 (stdlib only).
>   - **Tests:** the §6 tests pass.
>   - **Approved bytes:** committed data and goldens hash to the approved SHA-256 values.
>   - **Matrix:** the real matrix hash is unchanged.
> - **Merge gate:** the diff, the demo output and the test evidence are presented, and nothing is merged without the operator's explicit approval.
> - **Exercise:** AUTH-011 is exercised and spent on merge to `main`, followed by a closure record.
> - **Attribution:** no `Co-Authored-By` trailer and no "Generated with Claude Code" line on AUTH-011 commits or PRs.
> - **Register scope reservation:** the jurisdiction question stays open, as AUTH-007 to AUTH-009 recorded.

### Binding amendments at issuance (operator, verbatim)

> 1. **Commit 2 allowlist.** Commit 2 may modify `fusion_synthesis/data/style_allowlist.json` only if the fifth pairing requires it, and only after I approve the exact modified contents. No Python code or tests may change.
>
> 2. **Prompt ceiling.** The default is 900 characters, documented as a project convention. Pairs may override it within the validated range of 200–2,000 characters. Prompts are never silently truncated.
>
> 3. **Leak detector.**
> - The fixed stop-word list and the two-character minimum apply to individual-token matching only.
> - Full-phrase denylist matching is mandatory and is never weakened by those exclusions. For example, "The Medicine Seller" must always be detected as a complete phrase.
> - The style allowlist cannot override any full-phrase or token-level denylist match.
> - A leak detected in the prompt, any descriptor, or the composed paragraph suppresses the prompt in every output mode: the text card, `--json` (with `image_prompt` set to null), and `--prompt` (exit code 3, no prompt printed).
> - Automated negative controls must verify each behavior.
>
> 4. **Sequencing.** Implementation begins only after this issuance. Local content preparation and rendering follow it. My approval of the exact rendered content precedes committing that content.
>
> 5. **Anchors.** Source anchors are re-resolved by extraction at registration time.
>
> 6. **AUTH-004.** The missing-closure finding remains open and untouched. It is not an AUTH-011 objective.
>
> The register entry must record these amendments together with the corrected draft text.
>
> **AUTH-011 IS ISSUED BY THE OPERATOR, 2026-10-28.** Its authoritative text is the corrected AUTH-011 draft, §§1–10, as amended above.

### Operator directions during Stage A and Stage B (verbatim, recorded at landing)

> Begin Stage A: create a dedicated implementation branch; implement the authorized code and automated tests within the specified new-file scope; draft Maka × Vash first, including both character cards, the pair card, and the initial style allowlist; render the card locally and execute the applicable tests; stop and present the Stage B approval package for this pairing. Do not stage, commit, or push anything under `fusion_synthesis/data/` before my explicit approval.

> Creative direction (applies to all cards): a fusion must stand on its own as an original character. Small visual hints of the parents are welcome but optional, with no fixed number. Recognition should come mainly through the abilities, governing rule, limitations and concept. Visuals create curiosity; abilities and story reveal ancestry.

> Stage B approved: all four pairs at the exact bytes presented, plus the unchanged allowlist. Review points 1 and 3 accepted. Point 2: leave the source cards as they are. Proceed to Commit 1, then draft the fifth pair (The Medicine Seller × Re-l Mayer) and present it at Stage B

### Stage B approvals (exact approved bytes, SHA-256)

Approved by the operator on 2026-10-28 at Stage B. The committed bytes were verified against these values
before Commit 1.

| File (under `fusion_synthesis/data/`) | SHA-256 |
|---|---|
| `golden/maka__vash.txt` | `916a6fb3cea1f8b84e343f1d5b5f4c57c16b8995ca12c75debe15ea6245eabd8` |
| `golden/maka__vash.json` | `b75f5c3b5b497189bccd021602680f821292cb983838f55f12b859946a132add` |
| `golden/re_l_mayer__maka.txt` | `1097b25b6f447cd2a737315fdddfacc3ad9d64eda000d1f37aa58cf0f3667411` |
| `golden/re_l_mayer__maka.json` | `ec24522fc20cb641ec961f5f408bfa5b5bfa8b386db24ac307dc6901d6085802` |
| `golden/kino__vash.txt` | `f73aab47c35110d2e1cbd0fa01d04d630f46e881ca95558bac401ccb446f2677` |
| `golden/kino__vash.json` | `d933428e617e025e8396af36b56e671c78f796003356050787d20dc65025681b` |
| `golden/james_bond__kino.txt` | `3294edee0c1bbdd3829a05c720240778b619b2f1eac20b417db09e9f6b430789` |
| `golden/james_bond__kino.json` | `bcbf942fae8ff565e1ce56364f11e2e44bfa19438689f631c8302eb8806ee48a` |
| `style_allowlist.json` | `c858425c3b4f544803163125fce8526ddc49a69e6fcdcf92f1ae52d2ff4004da` |

### Implementation notes (recorded at landing; not part of the operator's issuance)

These notes record how the authorized text was implemented where it left a mechanism open, and
consequences found during implementation. They add no scope. The operator reviews them with the diff.

1. **Shared test support.** Synthetic-data builders used by several tests live in
   `fusion_synthesis/tests/__init__.py`, a file the issuance lists, and no separate support module was
   added. The builders use invented names only; no authored name appears in any `.py` file.
2. **Detector details.** Tokens are runs of Unicode letters and digits, lower-cased. Token matching
   ignores tokens shorter than two characters and a fixed stop-word list (`a`, `an`, `the`, `and`, `or`,
   `of`, `for`, `with`, `in`, `on`, `at`, `to`, `by`, `de`, `la`, `le`, `el`), defined once in
   `schema.py`; full-phrase matching never ignores them. The capitalized-word heuristic runs on the prompt
   body and on each descriptor, so descriptors are written in lower case apart from allowlisted terms.
3. **`--prompt` with no pair arguments** prints one prompt per passing card; a failing card writes its
   offending tokens to standard error, prints no prompt, and the run exits 3.
4. **Known consequence of amendment 3.** Token-level matching of multi-word names makes some ordinary
   words unusable in a given pair's descriptors (for example "three", through the property name "Three
   Day Rule", which is why the two Kino pairs use "angled half-length view"). This is the amended
   detector working as specified.
5. **Visual content direction.** Descriptors for the subject and the seven appearance slots contain no
   art-style terms; style appears only in the style slot and the parameters. The ability's visual leads
   the subject descriptor. Gender is left unspecified in fusion-facing text. The source cards were left as
   authored, so parent property descriptions still carry the pronouns of the parent character.
6. **Wording edits to approved outcome text.** Before approval, three trait-outcome sentences were
   neutralized (removing "her" and "she") and one was reworded to match the revised instrument; every such
   edit appears in the diffs the operator reviewed at Stage B.
7. **Margins.** The Maka × Vash prompt is 897 of 900 characters.
8. **Evidence at Commit 1.** The full suite (280 tests, 104 of them new) passed with exit code 0 locally
   on Python 3.12.10. A scratch-copy mutation check, whose script is not in the repository, broke 19
   protections one at a time and the tests caught all 19. Other Python versions and CI are recorded in
   the pull request.
9. **Outstanding at Commit 1.** Commit 2 (the data-only fifth pairing) and its own Stage B approval.

### Lifecycle

AUTH-011 is subject to the `Authorization Exercise and Closure` rule in this register
(`authorizations.md:833` onward). The operator's issuance states that AUTH-011 is exercised and spent on
merge to `main`, which is that rule's default exercise condition (§2). Appending this entry is not a
qualifying exercise. A commit on an implementation branch is not, by itself, a qualifying exercise. A
closure record follows the merge; exercise status is determined under that rule when the time comes and
is not asserted here.

### On `authorizations.md`'s own stated scope

Recorded explicitly, as AUTH-003, AUTH-006, AUTH-007, AUTH-008 and AUTH-009 recorded it:

1. `authorizations.md`'s introductory text (`authorizations.md:3-5`) describes the register as
   recording authorizations "to edit corpus text". Read strictly, that sentence does not mention
   source code or test files.
2. This entry does **not** determine that the register's subject matter generally encompasses source
   code or tests, and decides nothing about the register's jurisdiction over code.
3. This entry does **not** expand or amend the register's introductory definition, and does not
   depend on it being read broadly.
4. The authorization is an independent operator act; its authority comes from Kevin Brown's own
   determination, not from this register's jurisdiction.
5. Whether future code authorizations generally belong in this register, and under what definitional
   revision, is **not decided here** and remains open (`authorizations.md:837` records the same
   reservation).
6. AUTH-011's validity does not depend on resolving that question.

### Placement

This entry is appended after the final line of the register as it stood at `7d0fc9a` (line 2082),
so that no existing line moves. Its position after AUTH-009 and its closure record carries no meaning,
and it amends neither. The missing AUTH-004 closure record is not touched by this entry.

### AUTH-011 — Closure record

```
Exercise status:        EXERCISED AND SPENT
Landed as:              53dc5ac0f1d980788440f4955f208ad2c722271a
Pull request:           #11
Exercise recorded at:   2026-10-28 20:13:58 -0400
```

The first qualifying exercise was the merge of PR #11 into `main`, a merge commit made
2026-10-28T20:12:03-04:00 (2026-10-29T00:12:03Z; GitHub reports `mergedAt` 2026-10-29T00:12:04Z). Under
"Authorization Exercise and Closure" §2, that is the first time any part of the authorized act landed on
the authoritative branch. This record was added later; per §4 it documents an exercise that had already
occurred and does not imply AUTH-011 remained operative between the merge and this recording. The merge
was made on the operator's explicit approval, as a merge commit and not a squash or rebase, as AUTH-009
was.

Recorded because the merge SHA alone does not identify which reviewed commits were merged:

- Parents of the merge, read from the merge commit object itself: exactly two. First parent
  `7d0fc9acf2d57d03415ad93048f587a00aa7fcc8`, the prior `main`. Second parent
  `09cdc543173ed63718adfd820cd71ef8dda511cb`, the PR head the operator approved for merging, landed
  unchanged. The merged tree (`eb6a7861bff140951cc2d24cec9df7d3cd1176cf`) is identical to the approved
  head's tree, so nothing was added by the merge itself. The PR carried two commits and no others:
  `68baa28` (Commit 1: schema, loader, minimal assembler and renderer, style allowlist, demo command, ten
  test files, the four first approved pairings with goldens, and the register entry) and `09cdc54`
  (Commit 2: the fifth pairing, by authoring data only).
- Relative to the prior `main`, the merge adds 39 files and modifies one. The 39 added files are all under
  `fusion_synthesis/`. The one modified file is `docs/authorizations.md`, which was appended; the
  register's first 2,082 lines are byte-identical to the prior `main`.
- CI: PR run 40785527656 (`pull_request`, head `09cdc54`, the approved head) and push run 40792475383
  (the merge commit); `test (3.10)`, `test (3.11)` and `test (3.12)` completed with conclusion `success`
  in both. In the raw log of each of the three jobs of the merge-commit run, the core step reports
  `Ran 46 tests` and the full-suite step reports `Ran 280 tests`, both `OK`; all 104 new
  `fusion_synthesis` tests are logged; and no log line reports a failure or an error. (Three of the 104
  carry docstrings, so verbose unittest prints their `... ok` on the following line.) The approved-head
  PR run reported the same counts.
- No commit in the PR, not the merge commit, and not the PR description carries a `Co-Authored-By` trailer
  or a "Generated with" line, as the operator's attribution instruction directed.

**Approved content (Stage B, exact bytes, approved 2026-10-28).** Five pairings were approved, each at the
exact bytes presented. The SHA-256 values below were verified against the committed blobs before each
commit and again against the blobs on `main` after the merge.

| Pair (fusion name) | Golden snapshot | SHA-256 |
|---|---|---|
| Maka × Vash (Wren Calloway) | `maka__vash.txt` | `916a6fb3cea1f8b84e343f1d5b5f4c57c16b8995ca12c75debe15ea6245eabd8` |
| | `maka__vash.json` | `b75f5c3b5b497189bccd021602680f821292cb983838f55f12b859946a132add` |
| Re-l Mayer × Maka (Cassia Thorne) | `re_l_mayer__maka.txt` | `1097b25b6f447cd2a737315fdddfacc3ad9d64eda000d1f37aa58cf0f3667411` |
| | `re_l_mayer__maka.json` | `ec24522fc20cb641ec961f5f408bfa5b5bfa8b386db24ac307dc6901d6085802` |
| Kino × Vash (Hale Ostrander) | `kino__vash.txt` | `f73aab47c35110d2e1cbd0fa01d04d630f46e881ca95558bac401ccb446f2677` |
| | `kino__vash.json` | `d933428e617e025e8396af36b56e671c78f796003356050787d20dc65025681b` |
| James Bond × Kino (Marlow Quince) | `james_bond__kino.txt` | `3294edee0c1bbdd3829a05c720240778b619b2f1eac20b417db09e9f6b430789` |
| | `james_bond__kino.json` | `bcbf942fae8ff565e1ce56364f11e2e44bfa19438689f631c8302eb8806ee48a` |
| The Medicine Seller × Re-l Mayer (Odalys Fenn) | `the_medicine_seller__re_l_mayer.txt` | `8bb9d0191a8afc48a91b0ee4846da0c3596665c3da5dbc468c97e30faf694963` |
| | `the_medicine_seller__re_l_mayer.json` | `b48996140bb59654166690d40451a5bbe14a6e083ca6e22a13e8f9c26501af61` |
| Style allowlist (12 terms) | `style_allowlist.json` | `c858425c3b4f544803163125fce8526ddc49a69e6fcdcf92f1ae52d2ff4004da` |

The fifth pairing's approval carried one accepted-as-is point (the "charm" / "talisman" wording), recorded
below as a follow-up. The approved text is exactly what is on `main`.

**Reusability criterion (AUTH-011 §7), evidence.** The fifth pairing was added in Commit 2 by authoring data
only:

- `git diff --name-status 68baa28 09cdc54` listed exactly four added files, all under
  `fusion_synthesis/data/`: `characters/the_medicine_seller.json`, `pairs/the_medicine_seller__re_l_mayer.json`
  and the two goldens.
- Python files changed between the commits: 0. Test files changed: 0. `style_allowlist.json` changed: no.
  The register changed: no. The code and test tree objects are identical in the two commits.
- A clean export (`git archive`) of each commit passed the full suite (280 tests, exit code 0) and the
  demo (4 cards at Commit 1, 5 cards at Commit 2, 0 leaks).
- The data-driven tests cover the new card without modification. This was checked by corrupting only the
  new pair's data in a scratch copy (a parent name in a descriptor, a capitalized proper noun, a prompt over
  its ceiling); every corruption was caught. "The Medicine Seller" is detected as a full phrase.
- Separately, a scratch-copy mutation check (script not in the repository) broke 19 protections one at a
  time at Commit 1 and the tests caught all 19.

**Scope exercised.** The new top-level package `fusion_synthesis/` (schema, loader, minimal C5 assembler,
minimal C6 renderer with the fail-closed leak check, demo command), its data (six character cards, five
pair cards, the style allowlist and ten goldens) and its tests (ten test files, 104 tests), plus this
register's AUTH-011 entry. Phase 1 produces authored cards only. There is no runtime model call, no
dashboard or server integration, and no claim of arbitrary-input synthesis. A passing leak check means
compliance with the implemented detector only.

**Excluded surfaces, confirmed untouched by the merge.** The merge changes no path outside `fusion_synthesis/`
and `docs/authorizations.md`. Compared against the prior `main`, no difference exists in `dashboard.html`,
`server.py`, `mythos_sync.py`, `modality_classifier.py`, `logic_auditor.py`, `console.py`,
`fusion_engine/`, `.github/`, `README.md`, `test_engine.py`, `test_hypothesis_properties.py`,
`test_regression_case_001.py`, `test_dashboard_null_modality.py`, `test_dashboard_escaping.py`,
`test_server_hardening.py` or `docs/evidence/`. `openCase()` therefore remains unescaped (AUTH-010 is not
authorized). `containment_matrix.json` is not tracked by git; its SHA-256 on the working machine was
`3FA4D990C7877B63A5796BF33C43C28A0DC0C66F7C1DF91D0279FFCB50FB86AC` after the merge, unchanged from its
earlier observations. That is a local observation, not repository evidence.

**Recorded follow-ups (none authorized; none an objective of AUTH-011).**

1. **Wording fix.** The fifth card's concept says "paper charm" where the ability and rule say "paper
   talisman". Accepted as-is at approval; unifying them changes approved bytes and needs re-approval of
   the affected files and goldens.
2. **Style presets.** Selectable style presets at prompt time.
3. **Visual states.** A choice between resting and activation states for the image (a neutral portrait
   versus the ability in action).
4. **Backstory field.** A short backstory field on each card.
5. **AUTH-004 closure finding.** The register has no closure record for AUTH-004. This remains an open
   finding, was not investigated or repaired by AUTH-011, and is untouched by this record.

**Recorded residuals.** Token-level denylist matching makes some ordinary words unusable per pair (for
example "three" in the two Kino cards); the known Hypothesis `filter_too_much` flake in the pre-existing
property tests is unchanged and unfixed.

Per §6, this closure does not amend, broaden, narrow, reinterpret, ratify, or supersede AUTH-011's scope.
AUTH-011's grant record, including its original text, amendments and Implementation notes, is unchanged,
and the question of the register's jurisdiction over code remains as the grant record left it. This record
authorizes nothing further, including AUTH-010, the deferred `openCase()` escaping, any follow-up listed
above, or any other change.

---

## AUTH-010

```
Authorizes:        one bounded edit set to dashboard.html and one new top-level test
                   file, so that the case-file modal opened by openCase() escapes
                   matrix-derived text, returns before any modal-state mutation on a
                   missing entry or a non-string modality, restricts modality class
                   tokens to an allowlist, renders unresolved parent modalities
                   neutrally, and bounds dominance to 0-100
Target scope:      dashboard.html::openCase()
                   dashboard.html::modalityColor / modalityBg / modalityBd (their
                   only callers are inside openCase())
                   dashboard.html Helpers section, solely to add the allowlist helper
                   one new top-level test file: test_dashboard_opencase.py
Route:             operator determination (Act 1, FE Requirements §39 release,
                   recorded below) -> implement on a dedicated branch -> verify
                   against the checklist below -> this entry lands in the same PR as
                   the fix -> operator review of the diff and test evidence -> PR
                   merge on the operator's explicit approval -> closure record
Granted by:        Kevin Brown, operator
Granted at:        2026-10-30T14:02:08-04:00, in session
Basis:             `authorizations.md:2128-2129` (AUTH-010 reserved by the operator
                   for the `openCase()` escaping work); `authorizations.md:1316`
                   (AUTH-007's exclusion of `openCase()`); `authorizations.md:1506`
                   (AUTH-008 Act 1, under which `openCase()` remained held); FE
                   Requirements §39 (`fusion_engine_requirements_v0.1.md:1397`)
Status:            granted; NOT YET EXERCISED — no file within the scope of this
                   authorization has landed on main as of this recording
```

**What actually authorizes this, and what this entry is.** Two operator acts and one record, kept
separate on purpose:

- **Act 1 — the §39 release** is Kevin Brown's own act, stated in his own words below. It removes a
  prohibition and grants nothing.
- **Acts 2 and 3 — the implementation authorization and the new-file determination** are Kevin
  Brown's own act. They are what permit the `dashboard.html` edits and the one new test file.
- **This AUTH-010 record** is the archive of those acts. It creates no authority. The operator's
  issuance message states that the authorization is issued and directs implementation on a dedicated
  branch; this entry lands in the same PR as the implementation.

**Issuance record.** The authoritative text is the operator's issuance message, quoted below as
received in session, together with the revised AUTH-010 draft that message adopts ("issued as in the
revised draft"). The draft was prepared in session. The operator's issuance message was not
separately preserved outside the repository before this entry was written, so byte-level identity
with the operator's original transmission is not independently verifiable from inside the session.

**Grant time.** The issuance message below carries the literal placeholder `[HH:MM]` in its
`Granted at:` line, which is quoted as received. The `Granted at:` value in the header block above,
`2026-10-30T14:02:08-04:00`, is not taken from that line. It is the time Claude Code recorded for the
operator's human-typed issuance prompt (UTC `2026-10-30T18:02:08.521Z`, shown here at UTC−04:00 and
without the fraction): line 255 of
`C:\Users\User\.claude\projects\C--Users-User\8e4f7e35-82b2-49c1-a95d-3b078b47fb50.jsonl`, message
UUID `ad955e2e-0b01-40f3-9f00-2f8ea0a1f6bb`. The operator verified and adopted that value on
2026-10-30. It is the recorded submission time of the message, which is not necessarily the moment
the operator composed it.

### Operator statement (verbatim)

> AUTH-010 — ISSUED.
>
> Act 1 (§39 release): I release the FE §39 UNMODIFIED hold on dashboard.html,
> limited to (a) openCase(), (b) modalityColor(), modalityBg() and modalityBd(),
> whose only callers are inside openCase(), and (c) the Helpers section, solely
> to add the allowlist helper named in Act 2. Every other function or section of
> dashboard.html, and all other §39-held code, remain held exactly as recorded.
> This release removes a prohibition and grants nothing.
>
> Acts 2 and 3: issued as in the revised draft, with one amendment:
> - AC6 states the expected width for each input; values already normalised by
>   loadMatrix() are noted as such.
>
> Granted by: Kevin Brown, operator.
> Granted at: 2026-10-30T[HH:MM]-04:00
> Status: ISSUED.
>
> Recorded out-of-scope findings (not authorized), preserved for later
> prioritization:
> 1. loadMatrix() fabricates parent modality from the fusion's.
> 2. loadMatrix() unguarded fusion_name.split.
> 3. renderGrid() :494 arbitrary class token.
> 4. renderGrid() :495 throws on a truthy non-string modality, blanking the grid
>    on load.
>
> Create the dedicated branch from 67af9ef, demonstrate the pre-fix test
> failure, implement the authorized changes, run verification, and prepare the
> register entry. Local commits on the branch are permitted. Stop with the local
> diff, commit list and evidence. Do not push or create a PR until I separately
> authorize those actions.
>
> No Co-Authored-By trailer or "Generated with Claude Code" line on any commit
> or PR.

### Acts 2 and 3 — revised draft as adopted (reproduced from the session; the issuance message above is the authority)

**Act 2 — Implementation.** In `dashboard.html`, and only in `openCase()`, `modalityColor()`,
`modalityBg()`, `modalityBd()` and the Helpers section:

1. **Escaping.** Wrap every matrix-derived interpolation in `openCase()` in the existing `esc()`
   helper: `alpha.name`, `beta.name`, `l.power`, `l.transposed_to`, `l.cost`, `l.reason`,
   `lore_summary`, each `approved_powers` item, `influence_pattern`, `rhetorical_style`, each tag,
   and `id`, `engine_version`, `created_at`, `biome` and `dominant`. The existing `|| '—'` and
   `|| '?'` fallbacks stay inside the call.
2. **Guard.** Before the first mutation, return without throwing when the entry is missing or
   `typeof f.modality !== 'string'` (null, undefined, number, object, array).
3. **Badge.** An allowlist helper returns a modality only when it is exactly `LEGACY`, `GROUNDED` or
   `HIGH_CONCEPT`, by explicit membership rather than object lookup. A valid modality keeps today's
   class and text exactly. An unknown string opens the modal with a bare `card-badge` and the raw
   value set through `textContent`.
4. **Reasons.** Escape `l.reason`. The `l.reason ? … : ''` truthiness test is unchanged.
5. **Parent pills.** Remove the `|| f.modality` fallback. A parent modality that is not on the
   allowlist renders a neutral pill (`--muted`, `--surface2`, `--border2`, label `—`) and never
   inherits the fusion's modality or defaults to HIGH_CONCEPT. `modalityColor/Bg/Bd` return the
   neutral values for any value the allowlist rejects.
6. **Dominance.** Coerce with `Number()`, treat a non-finite result as 50, then clamp to 0-100. The
   one value feeds the bar width and both labels. No rounding.
7. **Preservation.** Section structure, labels, counts, the all-clear text and benign visible text
   are unchanged.

**Act 3 — New file `test_dashboard_opencase.py`.** Standard library only, with `node` as a
subprocess. It fails, and never skips, if `node` is unavailable. Fixtures are literal dicts. It
never calls `save_to_matrix` or `export_for_web` and never touches `containment_matrix.json`. It
imports nothing from existing test modules. It must fail against the pre-fix `dashboard.html` and
pass after the fix. Its self-contained harness runs the dashboard `<script>` in a vm with a fake DOM
that provides `modal-title` (`textContent`), `modal-badge` (`textContent`, `className`),
`modal-body` (`innerHTML`) and `case-overlay` (`classList`, add/remove recorded), each pre-filled
with a sentinel so a partial mutation is visible. Entries load through the unchanged `loadMatrix()`
and an in-memory `fetch`.

**Acceptance criteria**

- **AC1** Each interpolated field in Act 2.1, set to `<img src=x onerror=alert(1)>&"'`, leaves no
  `<img` in `modal-body`, shows the entity-escaped form, and round-trips through `html.unescape`.
  A benign token per field proves the field is rendered at all.
- **AC2** A missing index, and a modality of `null`, `undefined`, `5`, `{}` and `[]`, throw nothing,
  leave all four elements identical to their pre-call snapshots, and never add `open` to the overlay.
- **AC3** `LEGACY`, `GROUNDED` and `HIGH_CONCEPT` give `card-badge <VALUE>` and the value with `_`
  replaced by a space.
- **AC4** For string inputs only (`FOO`, `FOO_BAR`, `legacy`, empty string, `GROUNDED extra`, a value
  containing a double quote and `onmouseover=`, `__proto__`, `constructor`, `toString`, and the
  hostile string), the badge class token set is exactly `["card-badge"]`, the overlay opens, and
  `textContent` equals the raw value.
- **AC5** Reasons of `null`, undefined, `""` and `0` render no row paragraph. A present reason renders
  exactly one per transposed, unverified and grounding-unavailable row, and a hostile reason is
  escaped. The approved row never renders a reason.
- **AC6** Dominance, expected width and labels. Inputs set after `loadMatrix()` has run, so that its
  own normalisation is bypassed: `-10` → 0; `150` → 100; `"70"` → 70; `42.5` → 42.5 (not rounded);
  `NaN`, `Infinity`, `-Infinity`, `null`, `"abc"` and `{}` → 50. Inputs that `loadMatrix()` has
  already normalised before `openCase()` runs (`if (!f.dominance) f.dominance = 50`): `null` and `0`
  → 50, noted as such. In every case the width and both label values are plain numbers, and the two
  labels sum to 100.
- **AC7** A benign full entry keeps its title, badge, three section titles, power pills with the
  signature star, and a pinned visible text that was captured from the unmodified `openCase()` on
  the baseline.
- **AC8** A parent modality that is `null`, absent, unknown, non-string or hostile renders the neutral
  pill and never the `--high`, `--ground` or `--legacy` variables, and the other parent is
  unaffected. Valid parents render exactly as before.
- **AC9** `test_dashboard_null_modality.py` and `test_dashboard_escaping.py` are unmodified and pass.
- **AC10** The diff contains exactly `dashboard.html` and `test_dashboard_opencase.py`, apart from this
  separately authorized register maintenance.

### Explicit exclusions

No governed reason generation or propagation, and no change to Contract 001 §5.1 / I5 behaviour. No
change to `loadMatrix()` or `renderGrid()`. No engine or server change. No change to any existing test
file. No edit to a locked document. No change to the two untracked scratch files. No CI config change.
No unrelated dashboard work. No §39 release beyond Act 1.

### Verification evidence (as of local commit `162d4f0`, before this entry was added)

Implementation commits on branch `auth-010-opencase-hardening`, created from
`67af9ef124ded94795a11960c1b482e76a7359ac`: `ef8dfc5` (new test file, committed ahead of the fix) and
`162d4f0` (the `dashboard.html` change).

- **Pre-fix failure.** Against the unmodified `dashboard.html` at `67af9ef`, `python -m unittest
  test_dashboard_opencase -v` ran 9 tests and reported 52 subtest failures across 6 of them
  (dominance 7, field escaping 23, guard 7, reason presence 1, unknown-string modality 9, neutral
  parent pill 5). The three preservation tests (valid badges, valid parents, normal rendering) passed
  both before and after. The failures include `f.modality.replace is not a function` and
  `Cannot read properties of null (reading 'replace')` from the guard cases, unescaped `<img` in the
  modal body, extra class tokens, `NaN`, `-10` and `Infinity` in the bar width, and
  `Malcolm X · GROUNDED` where a neutral pill is required. The full output of that run is preserved,
  unmodified, at `C:\Users\User\WorldCraft-Evidence\auth010_prefix_run.txt` (184,801 bytes, SHA-256
  `a8a23b006bbd64f1c6b6df48adf6960e1dcc9c91aea6b1fafb5af951401e8e54`), outside the repository.
- **Post-fix.** The same command ran 9 tests, OK.
- **Existing tests.** `python -m unittest test_engine` ran 46 tests, OK. `python -m unittest discover
  -p "test_*.py"` ran 289 tests, OK. The Hypothesis `filter_too_much` flake did not fire in this run.
  `test_dashboard_null_modality.py`, `test_dashboard_escaping.py` and `test_engine.py` are identical
  to `67af9ef` (`git diff --exit-code`).
- **Diff.** `git diff --name-only 67af9ef...162d4f0` lists exactly `dashboard.html` and
  `test_dashboard_opencase.py`. Every hunk in `dashboard.html` lies inside `openCase()` or the
  Helpers section.
- **`containment_matrix.json`.** Its SHA-256 on the working machine was
  `3FA4D990C7877B63A5796BF33C43C28A0DC0C66F7C1DF91D0279FFCB50FB86AC` before and after the test runs.
  The file is not tracked by git, so this is a local observation, not repository evidence.
- **Not run.** The CI steps `python fantasy_kingdom_generator.py` and `python mythos_sync.py` were not
  run, because `mythos_sync.py` can persist into `containment_matrix.json`. No real-browser gate was
  performed; the tests exercise `openCase()` under `node` with a fake DOM only.

### Recorded out-of-scope findings (not authorized)

As recorded in the operator statement above: (1) `loadMatrix()` fabricates a parent modality from the
fusion's (`dashboard.html:439-440`); (2) `loadMatrix()` calls `fusion_name.split` unguarded; (3)
`renderGrid()` at `:494` emits an arbitrary class token; (4) `renderGrid()` at `:495` throws on a
truthy non-string modality, blanking the grid on load. One further observation of the implementer, not
part of the operator's list and not authorized: `loadMatrix()` replaces any falsy `dominance`,
including a legitimate `0`, with 50 before `openCase()` runs, so the 0-100 clamp in `openCase()` can
never see an original `0` from a loaded matrix.

### Relation to AUTH-007 and AUTH-008

AUTH-007 excluded "openCase() in full, including reason display" (`authorizations.md:1316`), and
AUTH-008 Act 1 left `openCase()` held (`authorizations.md:1506`). Each exclusion limits only its own
grant. AUTH-010 is a new and independent grant, and its limited `openCase()` work is newly permitted
despite those exclusions. This entry does not amend, broaden, narrow, reinterpret or supersede
AUTH-007, AUTH-008 or any other entry, or their historical records.

### Lifecycle

AUTH-010 is subject to the `Authorization Exercise and Closure` rule in this register
(`authorizations.md:833` onward). The operator's draft provides that it is exercised and spent on
merge to `main`, which is that rule's default exercise condition. Appending this entry is not a
qualifying exercise. A commit on an implementation branch is not, by itself, a qualifying exercise. A
closure record follows the merge. This record authorizes nothing further, including any of the
out-of-scope findings above.

**Merge gate.** Before any push, PR or merge, the diff and test evidence are presented for operator
review. As of this recording the operator has not authorized a push or a PR.

### On `authorizations.md`'s own stated scope

This entry does not determine that the register's subject matter generally encompasses source code or
tests, does not expand or amend the register's introductory definition, and does not depend on it being
read broadly. The question remains open as `authorizations.md:837` and AUTH-007 record it. AUTH-010's
validity does not depend on resolving it.

### Placement

This entry is appended after the final line of the register as it stood at `67af9ef`, so that no
existing line moves. Its position after AUTH-011 and that entry's closure record carries no meaning,
and it amends neither. The sentence in AUTH-011 recording that "AUTH-010 is reserved … and the numbering
skips it deliberately" (`authorizations.md:2128-2129`) is a historical statement and is left unedited.

---

### AUTH-010 — Closure record

```
Exercise status:        EXERCISED AND SPENT
Landed as:              79c32e304d0ed701c53ed89589bc2fd786db5aab
Pull request:           #12
Exercise recorded at:   2026-11-01 22:20:37 -0500
```

The first qualifying exercise was the merge of PR #12 into `main`, a merge commit made
2026-10-30T14:43:45-04:00 (2026-10-30T18:43:45Z; GitHub reports `mergedAt` 2026-10-30T18:43:46Z). Under
"Authorization Exercise and Closure" §2, that is the first time any part of the authorized act landed on
the authoritative branch. This record was added later; per §4 it documents an exercise that had already
occurred and does not imply AUTH-010 remained operative between the merge and this recording. GitHub
attributes the merge to the account `GodSpeed313`. The merge was made as a merge commit, not a squash or
rebase.

**Operator merge authorization (operator statement).** On 2026-11-01 the operator stated to Claude Code, in
session, that he explicitly approved the merge of PR #12 before it occurred, conditional on successful
completion of the browser acceptance checks and merge preconditions, and that Claude Code reported that all
required conditions passed before executing the merge. This statement is recorded as made. Neither the
approval nor the report is independently verifiable from the repository or the evidence directory, and this
record does not verify them.

Recorded because the merge SHA alone does not identify which reviewed commits were merged:

- Parents of the merge, read from the merge commit object itself: exactly two. First parent
  `67af9ef124ded94795a11960c1b482e76a7359ac`, the prior `main`. Second parent
  `a0e6621cd1e374037bf0d8f5e2e3864e4c54ea84`, the PR head, landed unchanged. The merged tree
  (`13a67f092dbf264d67aa5dbaa9a68c7abc087b77`) is identical to the PR head's tree, so nothing was added by
  the merge itself. The PR carried three commits and no others: `ef8dfc5` (the new test file, committed
  ahead of the fix), `162d4f0` (the `dashboard.html` change) and `a0e6621` (the register entry).
- The merge changes exactly three files relative to the prior `main`: `dashboard.html` (modified),
  `docs/authorizations.md` (appended; no existing line changed, and the register's first 2,616 lines are
  byte-identical to the prior `main`) and `test_dashboard_opencase.py` (added). On `main`, `dashboard.html`
  has SHA-256 `e0fbbd1937c80fe38783ac336ad6f33aa1b7af5ecae37ca504153aa62b62ad28` and
  `test_dashboard_opencase.py` has SHA-256 `b837527365cd2cf6b9c7e7b179ec4a6232d9c0fbbd30d1d5f8fc6753233f9a29`.
- CI: PR run 41108161456 (`pull_request`, head `a0e6621`, the approved head) and push run 41109379603 (the
  merge commit); `test (3.10)`, `test (3.11)` and `test (3.12)` completed with conclusion `success` in both.
- None of the three PR commits, not the merge commit, and not the PR description carries a `Co-Authored-By`
  trailer or a "Generated with" line, as the operator's attribution instruction directed.

**Automated test results.** In the raw logs of each of the six jobs, the log reports `Ran 46 tests` and
`Ran 289 tests`, with two bare `OK` lines; all nine `test_dashboard_opencase` methods are reported `ok`; and
no log line reports a failure, an error, a skip, an expected failure or an unexpected success. (Docstring-bearing
tests print their `... ok` on a following line under verbose unittest.) Passing subtests print no line of their
own, so the logs establish that the nine methods passed but not how many subtests each ran. The pre-fix run
recorded in the grant record is unchanged.

**Browser acceptance (operator statement).** The operator states that Claude Code performed browser
acceptance checks, using its browser tool, against a disposable clone of commit `a0e6621`, and that the
results were reported in session. No separate browser-evidence folder was preserved: the evidence directory
contains no AUTH-010 browser-verification folder, and the results are not recorded in this register. The
checks were performed by Claude Code, not by the operator. The grant record's verification evidence is as of
local commit `162d4f0` and records that no real-browser gate had been performed at that time; it is unchanged.

**Scope exercised.** Relative to the prior `main`, `dashboard.html` differs in 25 hunks. Mapped
programmatically, every hunk lies inside `openCase()`, `modalityColor()`, `modalityBg()`, `modalityBd()` or the
one function added, `modalityToken()`. The new test file defines nine tests.

**Excluded surfaces, confirmed untouched by the merge.** In `dashboard.html`, `loadMatrix()`, `renderGrid()`,
`esc()` and `overlayClick()` are byte-identical to their text at `67af9ef`, compared programmatically. The
merge changes no path other than the three above. Compared against the prior `main`, no difference exists in
`server.py`, `mythos_sync.py`, `modality_classifier.py`, `logic_auditor.py`, `console.py`, `fusion_engine/`,
`fusion_synthesis/`, `.github/`, `README.md`, `test_engine.py`, `test_hypothesis_properties.py`,
`test_regression_case_001.py`, `test_dashboard_null_modality.py`, `test_dashboard_escaping.py`,
`test_server_hardening.py` or `docs/evidence/`. The out-of-scope findings recorded in the grant record are
therefore not addressed by the merge.

Per §6, this closure does not amend, broaden, narrow, reinterpret, ratify, or supersede AUTH-010's scope.
AUTH-010's grant record, including its original `Status:` line, is unchanged, and the question of the
register's jurisdiction over code remains as the grant record left it. AUTH-010 holds no remaining
implementation authority: it is spent in full under §2. This record authorizes nothing further, including any
of the out-of-scope findings recorded in the grant record or any other work.

---

## AUTH-012

```
Authorizes:        production, return, persistence and display of per-input reasons
                   on a CAUTIONARY fusion result, as a new `reasons` list on the
                   returned fusion profile, plus one new top-level test file
Target scope:      modality_classifier.py::classify_fusion()
                   mythos_sync.py::build_legacy_profile()
                   dashboard.html::renderGrid(), the null-modality card branch only
                   one new top-level test file: test_cautionary_reasons.py
                   (modality_classifier.py::classify() is NOT released)
Route:             operator issuance (below) -> implement on a dedicated local branch
                   -> verify against the acceptance criteria and browser gate ->
                   this entry lands in the same PR as the fix -> operator review of
                   the diff and evidence -> push/PR only on separate operator
                   authorization -> PR merge on the operator's explicit approval ->
                   closure record
Granted by:        Kevin Brown, operator
Granted at:        2026-11-02T00:14-05:00 (as stated in the issuance message)
Basis:             Contract 001 §5.1 ("the reason must travel with the result");
                   Contract 003 I5 ("Every terminal state carries its reason to the
                   output"); Ruling 003 §3.3 and §6.1, which carry that requirement
                   and extend nothing; AUTH-007 and AUTH-008, which each excluded
                   this work from their own grants; FE Requirements §39, released
                   ONLY for the surfaces named above
Status:            granted; NOT YET EXERCISED — no file within the scope of this
                   authorization has landed on main as of this recording
```

**What this entry is.** The operator's issuance message below is the authority. This AUTH-012
record is its archive and creates no authority. It lands in the same PR as the implementation.

**Issuance record and draft identity.** The issuance adopts the reviewed draft `AUTH-012_DRAFT.md`,
SHA-256 `60f69e0dc90bd274d1275d41c2d706baefee69d08ad87cb5922430eec5e401e6`. That hash identifies the
original reviewed draft, not the amended instrument; no hash of the amended instrument is claimed.
Claude Code verified on 2026-11-02, before the issuance, that its scratchpad copy of the draft hashes
to that value, and read the draft in full against the amendments. The draft file lives in Claude
Code's session scratchpad outside the repository and is not committed.

**Grant time.** The `Granted at:` value is quoted from the issuance message as received. It followed
a Claude Code reading of the machine clock, `2026-11-02T00:14:59-05:00` (Eastern Time), which the
operator then used in the issuance. An earlier operator message whose `Granted at:` line carried the
placeholder `2026-11-01THH:MM-05:00` was not acted on: Claude Code stopped and requested the actual
time, as that message required.

### Operator statement (verbatim)

> # WorldCraft-Visuals — AUTH-012 ISSUANCE
>
> **AUTH-012 — ISSUED**
>
> **Granted by:** Kevin Brown, operator
> **Granted at:** 2026-11-02T00:14-05:00
> **Status:** ISSUED — NOT YET EXERCISED
>
> I authorize AUTH-012 using the reviewed draft `AUTH-012_DRAFT.md`, identified by SHA-256:
>
> `60f69e0dc90bd274d1275d41c2d706baefee69d08ad87cb5922430eec5e401e6`
>
> The hash identifies the original reviewed draft, not the amended issuance.
>
> The draft is adopted **subject to the following controlling amendments**. Where the draft conflicts with these amendments, these amendments govern.
>
> ## 1. Exact §39 release
>
> Release only these three implementation surfaces:
>
> - `modality_classifier.py::classify_fusion()`
> - `mythos_sync.py::build_legacy_profile()`
> - `dashboard.html::renderGrid()`, limited to its null-modality CAUTIONARY card branch
>
> `classify()` is NOT released. It must remain byte-identical.
>
> All other previously held code remains held.
>
> ## 2. Reason propagation
>
> Use this exact reason template:
>
> `'<name>' (<role>) is not in the character registry.`
>
> Preserve the character name verbatim as received by `classify()`.
>
> Roles are `alpha` and `beta`.
>
> When both characters are unregistered, preserve two reasons in alpha-then-beta order, even if both names are identical.
>
> For CAUTIONARY results, `classify_fusion()` must provide a `reasons` list. `build_legacy_profile()` must carry that list into the CAUTIONARY fusion profile.
>
> Resolved results must not contain a `reasons` key.
>
> Do not add §5.1 labels or change existing classification semantics.
>
> ## 3. Dashboard rendering
>
> In the null-modality CAUTIONARY card branch only:
>
> - Render each string reason in its own `<p class="audit-reason">` element.
> - Escape the reason using the existing `esc()` function.
> - Ignore non-string array elements without throwing.
> - Render no reason paragraphs for non-array `reasons` values.
> - Preserve the original order of string reasons.
> - Keep CAUTIONARY cards nonclickable.
> - Preserve ordinary card behavior.
>
> Do not alter other dashboard branches.
>
> ## 4. Tests and acceptance criteria
>
> Create the new self-contained `test_cautionary_reasons.py`.
>
> Preserve AC1–AC13 from the reviewed draft, except:
>
> **Amended AC8:** A mixed `reasons` array must render exactly its string elements, escaped and in original order, without rendering non-string elements or throwing.
>
> **New AC14:** Compare the CAUTIONARY return from `classify_fusion()` against literal baseline expectations from commit `0f1ea8e2d9bcd7eb4657963188b0be762f2b55fb`. The modified return must equal the baseline return with exactly one additional key, `reasons`, and no changes to baseline values or other keys.
>
> Before editing the classifier, verify whether the draft's `"dominant": None` and `"tags": []` values match that baseline. If they do not, stop and report the discrepancy.
>
> Ensure AC14 and the amended AC8 are covered by meaningful pre-fix failing tests. Tests must not merely reproduce implementation logic.
>
> Do not edit existing tests.
>
> ## 5. Browser acceptance gate
>
> Before any push, perform browser acceptance testing against a disposable clone or isolated test environment.
>
> Verify:
>
> - One unregistered character produces one visible reason.
> - Two unregistered characters produce two reasons in alpha-then-beta order.
> - Hostile character names are escaped and do not execute HTML or JavaScript.
> - Mixed arrays render only string reasons.
> - CAUTIONARY cards remain nonclickable.
> - Ordinary cards retain their existing behavior.
>
> Preserve screenshot and DOM evidence outside the repository under `WorldCraft-Evidence`.
>
> Record evidence paths, file sizes, SHA-256 hashes, and Claude Code as the test performer in the AUTH-012 register entry.
>
> If browser acceptance cannot be performed, report the limitation and stop before declaring completion.
>
> ## 6. Scope and exclusions
>
> Do not modify `save_to_matrix()` or its deduplication behavior.
>
> Do not migrate existing entries.
>
> Do not resolve Ruling 003 discrepancies, AUTH-003 closure debt, or previously deferred dashboard findings.
>
> Do not expand scope into unrelated code, tests, or governance.
>
> Exactly these five repository files are authorized to change:
>
> 1. `modality_classifier.py`
> 2. `mythos_sync.py`
> 3. `dashboard.html`
> 4. New `test_cautionary_reasons.py`
> 5. Append-only `docs/authorizations.md`
>
> Preserve all held code outside the exact release.
>
> ## 7. Execution and stopping point
>
> You are authorized to:
>
> 1. Verify the baseline and reviewed draft.
> 2. Create an isolated local implementation branch.
> 3. Write and run meaningful pre-fix failing tests.
> 4. Implement the narrowly authorized changes.
> 5. Run the full existing test suite and new tests.
> 6. Report local test results using the installed Python version. GitHub CI validation on Python 3.10, 3.11, and 3.12 will occur only after I separately authorize a push.
> 7. Perform and preserve browser acceptance evidence.
> 8. Append the AUTH-012 issuance and accurate lifecycle status to `docs/authorizations.md`.
> 9. Make local commits with no `Co-Authored-By` trailers and no `Generated with Claude Code` attribution.
> 10. Report the exact changed-file inventory, test results, hashes, evidence paths, and remaining residuals.
>
> **Do not push, open a pull request, merge, or clean up branches without my separate authorization.**
>
> If any baseline, scope, test, or evidence gate fails, stop and report rather than expanding the authorization.
>
> Proceed under AUTH-012 as issued above.

### Amendments to the reviewed draft, as recorded

The issuance states that its amendments govern where the draft conflicts with them. As understood
and applied by Claude Code:

- **§39 release.** `classify()` is not released and stays byte-identical. The draft's text that
  would release it "to the extent the operator's scope names it" is superseded.
- **Dashboard.** Non-string elements of a `reasons` array are ignored. The draft's illustrative
  expression did not filter them; the implementation adds `.filter(r => typeof r === 'string')`.
- **AC8** is amended as quoted. **AC14** is added as quoted.
- **Preserved from the draft:** the reason template, the alpha-then-beta ordering (including the same
  name in both roles), `reasons` absent (not empty) on resolved results, no change to
  `save_to_matrix()` or its deduplication, no migration of existing entries, and the draft's
  exclusions and recorded findings.
- **Added by the issuance:** the browser acceptance gate (below).

### Implementation and verification record

Performed locally by Claude Code on branch `auth-012-cautionary-reasons`, created from
`origin/main` at `0f1ea8e2d9bcd7eb4657963188b0be762f2b55fb`. The local `origin/main` reference was
verified equal to that commit; no fetch was performed. No push, PR or merge has occurred.

Commits (no `Co-Authored-By` trailer, no "Generated with Claude Code" line):

- `338405e` — Add CAUTIONARY reasons regression tests (AUTH-012). Committed before the fix.
- `e1edf11` — Carry CAUTIONARY reasons through classify_fusion, build_legacy_profile and the
  dashboard card (AUTH-012).

**Baseline check required by issuance §4.** The draft's `"dominant": None` and `"tags": []` were
verified against `0f1ea8e` before the classifier was edited. They match the baseline CAUTIONARY
return exactly.

**Pre-fix failure (AC10, AC14, amended AC8).** `test_cautionary_reasons.py` was run against the
unmodified baseline: 21 tests, `FAILED (failures=9, errors=15)`, counting sub-tests. The 15 errors
are `KeyError: 'reasons'`; the failures are the missing `reasons` key or no reason lines. Failing
before the fix: AC1, AC2, AC3 (CAUTIONARY `reasons` list), AC4, AC5, AC6, AC7 (reason lines and
escaping), AC8 (mixed array) and AC14. Passing before and after: AC3 (resolved results have no
`reasons` key and the pinned baseline key sets), AC7 (stub card not clickable, one card per entry),
AC8 (grid byte-identical to a literal baseline capture, normal card unchanged, non-array `reasons`
render no lines). Expected values in the file are literals; none is derived from the code under test.

**After the fix.** On Python 3.12.10 (the only installed version):

- `test_cautionary_reasons.py`: 21 tests, OK.
- `python -m unittest discover -p "test_*.py"`: 310 tests, OK (the 289 existing plus 21 new).
- `python -m unittest test_engine`: 46 tests, OK.
- The repository's `containment_matrix.json` had the same SHA-256 before and after the suite runs.
- GitHub CI on Python 3.10, 3.11 and 3.12 has NOT run. It occurs only after the operator separately
  authorizes a push. AC13 is therefore not yet satisfied.

**Byte preservation against `0f1ea8e` (AC11, AC12), compared programmatically.**

- Changed files: `modality_classifier.py`, `mythos_sync.py`, `dashboard.html`,
  `test_cautionary_reasons.py` (new). With this entry, `docs/authorizations.md` makes the five
  files issuance §6 authorizes.
- Diff: `modality_classifier.py` +11 (two comment lines and the `reasons` list before the CAUTIONARY
  return, and the `"reasons"` key at `modality_classifier.py:79`); `mythos_sync.py` +1
  (`mythos_sync.py:165`); `dashboard.html` 1 line changed (`dashboard.html:488`).
- Function-source equality with baseline: `classify()`, `load_matrix()`, `save_to_matrix()`,
  `export_for_web()` (Python, by AST) and `loadMatrix()`, `openCase()`, `esc()` (JavaScript)
  identical. The `dashboard.html` diff is a single line, so everything else in the file is
  byte-identical, including the normal-card branch. `generateFusion()` is covered by that
  single-line argument, not by a separate extraction.
- Byte-identical to baseline: `server.py`, `logic_auditor.py`, `console.py`, `fusion_engine/`,
  `fusion_synthesis/`, `.github`, `containment_matrix.json`, and all ten existing test files
  (AC9). The two untracked scratch files were not touched.

**Line shifts (known consequence, not corrected).** The draft predicted 9 inserted lines in
`modality_classifier.py` after line 62. The implementation inserts 10 lines there (the draft's code
plus two comment lines) and 1 more at the return, 11 in total; `mythos_sync.py` gains 1 line;
`dashboard.html` gains none. Governance citations of lines in those files at or after those points
have shifted by those amounts and are not corrected by this entry. The draft's list of citing
documents was not re-evaluated.

### Browser acceptance (performed by Claude Code)

Performed by Claude Code, not by the operator, on 2026-11-02, using the Chrome browser automation
extension, against a disposable clone of the branch at `e1edf11` (a temporary directory outside the
repository, deleted after the run). The page was served from the clone by `python -m http.server`
on 127.0.0.1:8123, not by `server.py`, because `server.py`'s Host allowlist is fixed to port 8000.
`containment_matrix.json` in the clone held four entries produced by the engine's own
`build_legacy_profile()` and `save_to_matrix()` and a fifth, the mixed-array entry, added by hand
because the engine cannot produce one. The card DOM was captured by the page posting its own grid
`outerHTML` to a short-lived local receiver, which has been stopped.

| Check | Result |
|---|---|
| One unregistered character, one visible reason | `Zed x Vash` card shows exactly one `audit-reason` line, alpha |
| Two unregistered, alpha then beta | `Zed x Yara` card shows two separate lines, alpha first |
| Hostile name escaped, nothing executes | The card name and reason carry the name as text; 0 `img` elements in the grid; `window.__pwned` stayed undefined |
| Mixed array renders only strings | `Mixed x Vash` renders `first <b>` and `second & last`, as text, in order; no `b` element |
| CAUTIONARY cards non-clickable | All four CAUTIONARY cards have no `onclick`; clicking the hostile-name card opened no case file |
| Ordinary card unchanged | `Bruce Lee x Vash` card keeps `onclick="openCase(3)"`, signature, biome and arrow; clicking opened its case file |

Evidence, stored outside the repository in `C:\Users\User\WorldCraft-Evidence\AUTH-012\`:

| File | Bytes | SHA-256 |
|---|---|---|
| `prefix_failure_run_20261102.txt` (pre-fix run, unmodified output) | 22067 | `099ddffa3f722a540d0f5447f829f5cb9983d01ee09f4cece91b77b8cb1280ec` |
| `browser_acceptance_screenshot_20261102.jpg` | 32056 | `cfd750ee9525d4a4921144945764481d1d3c4e998679a4a3e10147e3393e0e9f` |
| `browser_card_dom_20261102.html` (grid DOM) | 2021 | `b18ef619f087d90c889d13c375a0923cad04a5ed19ad343b1e56016acdb15856` |

### Residuals, unchanged and not addressed

Recorded findings from the reviewed draft remain open and were not touched: the `save_to_matrix()`
duplicate residual (an older persisted stub without `reasons` blocks a new stub for the same
`fusion_name`, so the dashboard would not show the reasons for that fusion); the Ruling 003 §2 /
Contract 001 §5.1 BLOCKED-versus-CAUTIONARY mismatch; the missing AUTH-003 closure record; and the
previously recorded deferred `loadMatrix()` and `renderGrid()` findings. Reason names are stored
unescaped; escaping happens at display, and any other consumer must escape.

### Lifecycle

Status: **ISSUED — NOT YET EXERCISED.** Appending this entry and committing on the implementation
branch are not a qualifying exercise. AUTH-012 defines no exercise condition of its own and follows
the register's `Authorization Exercise and Closure` rule: it is exercised and spent on merge to
`main`, and a closure record follows. No push, PR or merge is authorized; the diff, commit list and
evidence are presented for operator review first.

---

### AUTH-012 — Closure record

```
Exercise status:        EXERCISED AND SPENT
Landed as:              347044658fbb5a3941e0161062665d9b6ce789b9
Pull request:           #13
Exercise recorded at:   2026-11-03 21:14:18 -0500
```

The first qualifying exercise was the merge of PR #13 into `main`, a merge commit made
2026-11-02T11:11:37-05:00 (GitHub reports `mergedAt` 2026-11-02T16:11:37Z). Under "Authorization Exercise
and Closure" §2, that is the first time any part of the authorized act landed on the authoritative branch.
This record was added later; per §4 it documents an exercise that had already occurred and does not imply
AUTH-012 remained operative between the merge and this recording. GitHub attributes the merge to the account
`GodSpeed313`. The merge was made as a merge commit, not a squash or rebase. This record states no operator
approval of the merge: none is established by the repository or the evidence directory beyond that
attribution.

Recorded because the merge SHA alone does not identify which reviewed commits were merged:

- Parents of the merge, read from the merge commit object itself: exactly two. First parent
  `0f1ea8e2d9bcd7eb4657963188b0be762f2b55fb`, the prior `main`. Second parent
  `ee905cef3b7dfd71f0a5edd14acdbe7998871902`, the PR head, landed unchanged. The merged tree
  (`10e9f950c565dada0593b8cc5f192f1d8ec36a6b`) is identical to the PR head's tree, so nothing was added by
  the merge itself. The PR carried three commits and no others: `338405e` (the new test file, committed
  ahead of the fix), `e1edf11` (the code change) and `ee905ce` (the register entry).
- The merge changes exactly five files relative to the prior `main`: `dashboard.html`, `modality_classifier.py`,
  `mythos_sync.py` and `docs/authorizations.md` (all modified) and `test_cautionary_reasons.py` (added). The
  register's first 2,938 lines are byte-identical to the prior `main`, compared by SHA-256. At
  `347044658fbb5a3941e0161062665d9b6ce789b9` (the merge), the four files have these SHA-256 values: `dashboard.html`
  `f08db9c3e764444a430d7cfca9b7a0e69e08fd3f16952ef88ed800cd1c2f59bd`; `modality_classifier.py`
  `949dfbf9f42a90b2b91ac2c654b111c137e75d90d2c9a0ed9dff35fe2e6e3de8`; `mythos_sync.py`
  `864d3fd1cb0d610ed6bd07e4f408a8ee1b5c9e00117731dfdba815dc7be76c3c`; `test_cautionary_reasons.py`
  `d0111fb7e3d96995be5b5b6f4dae85d64a073f2350abe8e0bd3afc23d7ac8360`.
- CI: PR runs 41477348321 and 41477948827 (`pull_request`, head `ee905ce`, the PR head) and push run
  41479049786 (the merge commit); `test (3.10)`, `test (3.11)` and `test (3.12)` completed with conclusion
  `success` in all three runs.
- None of the three PR commits, not the merge commit, and not the PR description carries a `Co-Authored-By`
  trailer or a "Generated with" line, as the operator's attribution instruction directed.

**Automated test results.** In the raw logs of each of the nine jobs, the log reports `Ran 46 tests` and
`Ran 310 tests`, each followed by a bare `OK`, and no log line reports a failure, an error, a skip, an
expected failure or an unexpected success. Each run's logs contain 63 lines that name `test_cautionary_reasons`
(21 tests in the file, 3 jobs); this record does not tabulate their per-method results beyond the jobs' overall
`OK`. The pre-fix run recorded in the grant record is unchanged.

**Browser acceptance.** The grant record's implementation and verification record states that Claude Code
performed the browser acceptance gate. That record is unchanged and this closure does not re-perform it. The
three evidence files it lists, in `C:\Users\User\WorldCraft-Evidence\AUTH-012\`, were re-hashed on 2026-11-03
and match the sizes and SHA-256 values the grant record lists.

**Scope exercised.** Relative to the prior `main`, mapped programmatically: both hunks of
`modality_classifier.py` lie inside `classify_fusion()`; the one hunk of `mythos_sync.py` lies inside
`build_legacy_profile()`; the one changed line of `dashboard.html` lies inside `renderGrid()`, in the
`f.modality == null` card branch; `test_cautionary_reasons.py` is the one added file and defines 21 tests.

**Excluded surfaces, confirmed untouched by the merge.** `modality_classifier.py::classify()` is not changed.
Compared against the prior `main`, no difference exists in `server.py`, `logic_auditor.py`, `console.py`,
`fusion_engine/`, `fusion_synthesis/`, `.github/`, `README.md`, `test_engine.py`,
`test_hypothesis_properties.py`, `test_regression_case_001.py`, `test_dashboard_null_modality.py`,
`test_dashboard_escaping.py`, `test_dashboard_opencase.py`, `test_server_hardening.py` or `docs/evidence/`. The
merge therefore changes neither `save_to_matrix()` nor `server.py`, and the residuals recorded in the grant
record remain as that record left them.

Per §6, this closure does not amend, broaden, narrow, reinterpret, ratify, or supersede AUTH-012's scope.
AUTH-012's grant record, including its original `Status:` line and its "Lifecycle" statement, is unchanged,
and the question of the register's jurisdiction over code remains as the grant record left it. AUTH-012 holds
no remaining implementation authority: it is spent in full under §2. This record authorizes nothing further,
including any residual recorded in the grant record or any future authorization.

---

## Closure Records Placed Under Amendment 1

This section holds closure records recorded under the narrow exception in "Authorization Exercise and
Closure — Amendment 1 (Closure Placement)". It is a dedicated, append-only section at the tail of the register.
Each record names the authorization it closes by AUTH number and carries every field §3 requires.

### AUTH-003 — Closure record

```
Exercise status:        EXERCISED AND SPENT
Landed as:              c7f0ab790f386ae0a30fcdfe68bf5dfb3d8ed1ba
Exercise recorded at:   2026-11-03 21:14:52 -0500
```

(No `Pull request:` field: `c7f0ab7` was committed directly on `main`, and the GitHub API lists no pull request
associated with it.)

**Why this record is not inside AUTH-003's entry.** §3's default places a closure record inside the
authorization's own entry. For AUTH-003 that would insert text before every later entry in the register, moving
all of their lines. Entries after AUTH-003 cite lines of this register by number, and at least one of those
citations sits inside text quoted verbatim from an operator statement: AUTH-009's "Act 2 — Implementation
authorization (operator, verbatim)" cites `authorizations.md:1316`, and it is at line 1774 of the register as
it stands when this record is added. Correcting it would mean altering the operator's quoted words, which no
compliant edit does. An in-entry insertion would therefore leave that citation identifying different material
than it identifies now. That is the condition Amendment 1 describes. Convenience and formatting are not the
basis. No LOCKED document is affected either way: a search of the repository found two citations from LOCKED
documents into this register, `contract_001_domain_resolution.md:322`'s `authorizations.md:153-314` and
`ruling_003_fusion_level_result_derivation.md:405`'s `authorizations.md:3-5`, and both lie above AUTH-003.
This placement amends neither the rule nor Amendment 1.

By operator determination, verbatim operator statements preserved in this register are not subject to corrective editing; no compliant correction of the citation at line 1774 exists, and this AUTH-003 closure is the first application of Amendment 1's tail-section exception.

The first qualifying exercise was the landing of commit `c7f0ab7` on `main`, committed directly (no pull
request) 2026-09-14T00:22:36-04:00 as "fix: enforce Ruling 001 unresolved character handling". Under
"Authorization Exercise and Closure" §2, that is the first time any part of the authorized act landed on the
authoritative branch. This record was added later; per §4 it documents an exercise that had already occurred
and does not imply AUTH-003 remained operative between that commit and this recording. This is a historical
closure under §5, supported by the immutable repository evidence below.

Recorded as the evidence that establishes the exercise:

- `c7f0ab7` is on `main`'s first-parent history. Its parent is `1671165b6056cdb50885726a4ca86043247254e9`, the
  commit that recorded AUTH-003 (committed 2026-09-14T00:14:47-04:00), so no commit lies between the grant
  record and the exercise.
- The earliest GitHub-side evidence that the commit was on remote `main` is the push-triggered workflow run
  34805838223, branch `main`, created 2026-09-14T04:23:02Z. The exact push time is not recoverable from the
  repository.
- CI: in that run, `test (3.10)`, `test (3.11)` and `test (3.12)` completed with conclusion `success`; each job's
  log reports `Ran 46 tests` and `Ran 53 tests`, each followed by a bare `OK`.

**Scope exercised.** The commit changes exactly three files: `modality_classifier.py`, `mythos_sync.py` and
`test_engine.py`. Mapped programmatically, its nine hunks lie as follows: two inside `classify()` and two
inside `classify_fusion()` in `modality_classifier.py`; one inside `build_legacy_profile()` in `mythos_sync.py`;
two inside `test_unknown_character_defaults_to_grounded` and two inside
`test_unknown_characters_still_produce_a_valid_profile` in `test_engine.py`. Each of those is a function or test
the grant record names.

**Excluded surfaces, confirmed untouched.** The commit changes no path other than the three above, so
`logic_auditor.py`, `server.py`, `dashboard.html`, the Fusion Engine modules and every other file the grant
record excludes are unchanged by it. `logic_auditor.py`, `server.py` and `dashboard.html` were also compared
byte-for-byte across the commit and are identical.

**What this record does not establish.** It does not establish that the grant record's pre-commit verification
checklist was followed beyond what the diff and CI logs show, what the author ran locally, or whether the
operator approved the commit or the push. The grant record also states that the authorization "does not itself
declare Seam 1 implemented or verified". This closure does not declare it either.

Per §6, this closure does not amend, broaden, narrow, reinterpret, ratify, or supersede AUTH-003's scope.
AUTH-003's grant record, including its original `Status:` line and its acknowledgment, is unchanged, and the
questions it left open, including the register's jurisdiction over code, remain as that record left them.
AUTH-003 holds no remaining implementation authority: it is spent in full under §2. This record authorizes
nothing further.

---

## AUTH-013

```
Authorizes:        persistence of a CAUTIONARY result's reasons when an older, reason-less
                   record for the same fusion already exists: a fill-only addition of the
                   `reasons` key, plus one new top-level test file
Target scope:      mythos_sync.py::save_to_matrix(), the duplicate branch only
                   one new top-level test file: test_matrix_reasons_persistence.py
Route:             operator issuance (below) -> implement on a dedicated local branch:
                   this entry first, then the tests committed before the fix, then the
                   fix -> verify against the acceptance criteria -> pull request ->
                   operator review of CI on Python 3.10, 3.11 and 3.12 -> PR merge on the
                   operator's explicit approval -> closure record
Granted by:        Kevin Brown, operator
Granted at:        2026-11-03 22:19 -0500 (machine-clock reading, taken at the operator's
                   direction; see "Grant time")
Basis:             Contract 001 §5.1 (`contract_001_domain_resolution.md:198-213`), whose
                   "Critical property" requires that the reason "travel with the result and
                   may never be discarded on the way out"; Contract 003 I5
                   (`contract_003_gap5_surfaced_payload_preservation.md:193-194`): "Every
                   terminal state carries its reason to the output"; Ruling 003 §3.3 and §6.1
                   (`ruling_003_fusion_level_result_derivation.md:102`, `:170-173`), which
                   carry that requirement and extend nothing; the operator's reading of
                   "the output" (Decision D1 below); AUTH-012, which excluded
                   `save_to_matrix()` and recorded this defect as a residual; FE Requirements
                   §39 (`fusion_engine_requirements_v0.1.md:1397`), whose hold is released
                   ONLY for the surface named above
Status:            granted; NOT YET EXERCISED — no file within the scope of this
                   authorization has landed on main as of this recording
```

**What actually authorizes this, and what this entry is.** Two operator acts and one record, kept separate on
purpose. **Act 1** is the operator's §39 release: it removes a prohibition and grants nothing. **Act 2** is the
operator's implementation authorization: it grants exactly what it lists. **This entry** is the archive of both.
It creates no authority and lands in the same PR as the fix.

**Issuance record and draft identity.** The issuance adopts the reviewed draft `AUTH-013_DRAFT_REVISION1a.md`,
SHA-256 `efe5e5d86fc383ed4527fa9d60a5a849c110bd1273ae9445b469f7288e39d818`, accepts its `save_to_matrix()`
code block without modification, and lists four changes to incorporate. That hash identifies the reviewed
draft, not the issued text; no hash of the issued text is claimed. The issued text below is that draft with
the four listed changes applied and with these further edits only, which the operator did not list and which
he may reject: the draft banner and its "Revision 1a incorporates" paragraph are omitted; the five headings
marked "(proposed)" read "(as issued)"; the header's Granted at, Status and Route are filled in or conformed,
and the Route no longer names the waived browser gate and follows the issuance's order (this entry first, then
the tests, then the fix); the "Lifecycle and merge gate" sentence is conformed to the issuance, which
authorizes opening a pull request and withholds merging; and this paragraph, the Grant time paragraph, the
operator statement and the Placement section are added. The operator's pre-issuance decisions on more than one
matching record, a seventh test and the browser-gate waiver were stated in session in a message before the
issuance and are recorded in the issued text as D4, D7 and D8. The original draft (SHA-256
`6b2840ead41f2953d33e6eb6a31e2038ad68e533601350f274bf95b1a79ceb42`), the superseded first revision
(`79ce4583c29ec120db1a30b85511ca199529d1838552308293dee92880fb0e16`) and revision 1a are preserved in
`C:\Users\User\WorldCraft-Evidence\AUTH-013\`. The draft files are not committed.

**Grant time.** The `Granted at:` line of the issuance message, quoted below as received, carried the unfilled
template `[YYYY-MM-DD HH:MM -0500]`. Claude Code did not act on it, stopped, and offered to read the machine
clock. The operator replied "Use the clock." (quoted below). The `Granted at:` value in this entry's header is
the machine-clock reading taken for that purpose, 2026-11-03 22:19:56 -0500 (Eastern Time), shown to the
minute. An earlier reading of 2026-11-03 22:08:36 -0500, offered to the operator before his reply, was not
used. The value is the time the grant was recorded at the operator's direction. It was taken after the
issuance message was received and is not the time that message was composed.

### Operator statement (verbatim)

> AUTH-013 — Issuance
>
> I issue AUTH-013 as drafted in AUTH-013_DRAFT_REVISION1a.md (SHA-256 efe5e5d86fc383ed4527fa9d60a5a849c110bd1273ae9445b469f7288e39d818). The save_to_matrix() code block is accepted without modification. Incorporate only these changes into the issued text:
>
> 1. Wording: "the body of the else: branch is replaced by the block below."
> 2. Tests using export_for_web() run in a temporary working directory, restore the previous directory in a finally block, and are not run concurrently. The real matrix hash (3fa4d990…) is verified unchanged.
> 3. T1 locates the exported record by its identifying fields and asserts its reasons exactly equal the persisted reasons, in order. No equality is required on other exported fields.
> 4. T1–T7 capture stdout (e.g. contextlib.redirect_stdout to StringIO) so they do not depend on console encoding.
>
> Confirmed as intended: a record whose reasons is [] counts as having reasons and is never filled (T3).
>
> The superseded REVISION1.md stays preserved.
>
> Granted at: [YYYY-MM-DD HH:MM -0500]
>
> Implementation:
> - Branch auth-013-matrix-reasons from main at ae55bf08937c719685e56dc112f4b772feb12e9e.
> - Record the issued text in the register first; show me the exact entry and its diff before committing it.
> - Commit the test file next; demonstrate T1 and T7 failing and T2–T6 passing against unmodified code.
> - Then the fix; all seven tests and the full suite pass.
> - Open a PR. Stop before merging: I'll review CI on 3.10–3.12 and approve the merge.
> - No trailers. Parked residuals stay parked.

The operator's reply to Claude Code's request for the grant time, quoted as received:

> Use the clock.

### Defect (verified 2026-11-03 in a disposable copy of `main`; the real matrix was not touched)

`save_to_matrix()` skips a profile whose `(fusion_name, signature_ability)` matches a saved entry. A CAUTIONARY
profile has no `signature_ability`, so its key is `(fusion_name, None)`. The function only appends or skips. An
older reason-less stub for a `fusion_name` therefore permanently shadows a newer stub carrying `reasons`: one
entry remains and `reasons` is not persisted. The `/fuse` response still carries the list; the dashboard, which
reads the matrix, shows none. The duplicate check never reads `state`.

### Operator decisions recorded for this authorization (as issued)

- **D1 — "the output".** In the operator's words: *"The output" in Contract 003 I5 and Contract 001 §5.1 includes
  the persisted matrix record when that record supplies the displayed fusion result.* This is the basis on which
  persistence of reasons is within the governed requirement. It is the operator's reading, not a ruling's text.
- **D2 — fill-only.** The repair adds a missing `reasons` key and does nothing else.
- **D3 — no precedence rule.** The repair does not decide which of two records wins. Where both carry `reasons`
  and they differ, the existing record is left exactly as it is (case R3). General record replacement is out of scope.
- **D4 — more than one matching record (CONFIRMED by the operator before issuance).** The duplicate check prevents
  new duplicates, but a matrix could already hold more than one entry with the same key. The repair fills **every**
  matching record that lacks the key, when the incoming profile supplies a non-empty `reasons` list, and never
  replaces existing reasons on any record. It does not alter other fields, reorder records, consolidate
  duplicates, or establish general record-precedence behavior.
- **D5 — state-agnostic.** The condition tests whether `reasons` is present, never `state`. The repair reads and
  writes no `state`. BLOCKED-versus-CAUTIONARY reconciliation is not relied on and not decided.
- **D6 — no migration.** Existing entries are not rewritten except by a later save of the same fusion.
- **D7 — browser gate waived.** The manual browser acceptance gate is waived. In its place, T1 asserts that the
  reasons filled into the persisted matrix also appear correctly in `export_for_web()` output. That tests the
  repaired persistence-to-export path. The dashboard rendering code is unchanged and was browser-verified under
  AUTH-012.
- **D8 — T7.** A seventh test covers two pre-existing records that share the duplicate key.

### Act 1 — §39 release (as issued)

The operator releases FE Requirements §39 "Existing WorldCraft-Visuals code — UNMODIFIED" **only** for the
duplicate branch of `mythos_sync.py::save_to_matrix()`. Every other part of §39 remains held, including all other
functions in `mythos_sync.py` and `modality_classifier.py`, `server.py`, `dashboard.html` and the successor-contract hold.

### Act 2 — Implementation (as issued)

**Change to `mythos_sync.py::save_to_matrix()`**, in the `else:` branch only. The `is_duplicate` expression and the
`if not is_duplicate:` branch are not edited. The body of the `else:` branch is replaced by the block below.

```python
    else:
        # AUTH-013: fill-only. Add a missing `reasons` key to an existing record for the same
        # fusion; never replace existing reasons, never touch any other field or record.
        incoming = profile.get("reasons")
        filled = False
        if isinstance(incoming, list) and incoming:
            for m in matrix:
                if (m.get("fusion_name") == profile.get("fusion_name") and
                        m.get("signature_ability") == profile.get("signature_ability") and
                        "reasons" not in m):
                    m["reasons"] = list(incoming)
                    filled = True
        if filled:
            with open(MATRIX_FILE, 'w') as f:
                json.dump(matrix, f, indent=2)
            print(f" ✅ [SERVER] Added reasons to existing fusion: {profile['fusion_name']}")
        else:
            print(f" ⚠️ [SERVER] Duplicate fusion detected. Skipping save.")
```

Properties, each testable: **idempotent** (after a fill the key exists, so a repeat skips); **no new records**
(nothing is appended in this branch); **no overwrite** (the key must be absent; no other key is assigned);
**other records unchanged** (the loaded list is rewritten whole, as the append path already does, and only matching
records lacking the key gain one key); **unchanged when the incoming list is empty or not a list**.
Every matching record lacking the key is filled (the loop has no early exit), and records are neither reordered
nor consolidated (D4). `server.py` is not edited: its single call (`server.py:146`) already passes the profile.

### Act 3 — New file `test_matrix_reasons_persistence.py` (as issued)

Seven tests, committed **before** the fix, each patching `mythos_sync.MATRIX_FILE` to a path inside a temporary
directory (the pattern of `test_engine.py`'s matrix tests) and asserting that path is inside that directory, so
the real `containment_matrix.json` is never reached. Each test captures standard output (for example with
`contextlib.redirect_stdout` into a `StringIO`) so that no test depends on console encoding. `export_for_web()`
reads through `MATRIX_FILE` but writes the hard-coded relative path `containment_matrix.json`, so any test that
calls it runs in a temporary working directory, restores the previous directory in a `finally` block, is not run
concurrently with any other test, and asserts that the file it then reads is inside the temporary directory:

1. **T1 fill.** A seeded old stub (no `reasons`) plus a new stub with non-empty `reasons` leaves exactly one entry;
   its `reasons` equals the incoming list in order; every other key and value of the seeded record is unchanged.
   Then `export_for_web()` is called: the exported record is located by its identifying fields (`fusion_name`
   and `signature_ability`), and its `reasons` exactly equal the persisted reasons, in order. No equality is
   required on any other exported field. *Expected to fail before the fix.*
2. **T2 idempotence.** Saving the same new stub again leaves the file byte-identical to its state after T1's save.
3. **T3 differing reasons.** An existing record that already has `reasons` (including an empty list) is left
   unchanged when the incoming stub carries different reasons (pins D3; this is a characterization, not a rule).
4. **T4 unrelated records.** In a multi-entry matrix, every non-matching entry is byte-identical after the save,
   in the same order, and the count is unchanged.
5. **T5 resolved duplicates.** A duplicate resolved profile (no `reasons`) is still skipped and no `reasons` key
   appears; a save with a different `signature_ability` is still appended as before.
6. **T6 no-op inputs.** An incoming profile whose `reasons` is empty, absent, or not a list leaves the file unchanged.
7. **T7 two matching records.** The matrix is seeded directly with two records that share one duplicate key, one
   already holding `reasons` and one lacking the key, plus unrelated records. After a save whose incoming
   `reasons` is a non-empty list: the record lacking the key receives the incoming list; the record already
   holding `reasons` equals, as a parsed record, its value before the save; no record is appended; the count and
   order are unchanged; every unrelated record is unchanged. Records are compared individually, not by comparing
   whole-file bytes. *Expected to fail before the fix.*

### Acceptance criteria (as issued)

- **AC1–AC7.** T1–T7 pass after the fix. Before the fix, the recorded run shows T1 and T7 failing and T2–T6 passing
  as characterization, with the failing output preserved unmodified.
- **AC8.** The existing `test_engine.py` matrix tests (round trip, duplicate not saved twice, different signature kept)
  and the full suite pass unchanged on Python 3.10, 3.11 and 3.12 in CI, with the new file included.
- **AC9.** The diff touches only `mythos_sync.py` (the `else:` branch of `save_to_matrix()`), the new test file, and
  `docs/authorizations.md` (append only). `classify()`, `classify_fusion()`, `build_legacy_profile()`,
  `load_matrix()`, `export_for_web()`, `server.py` and `dashboard.html` are identical to `main`.
- **AC10.** The real `containment_matrix.json` has the same SHA-256
  (`3fa4d990c7877b63a5796bf33c43c28a0dc0c66f7c1df91d0279ffcb50fb86ac`) before and after development and testing.
- **AC11 — browser gate: WAIVED by the operator (D7).** No manual browser acceptance is required or performed.
  T1's export assertion stands in for it, and covers the persistence-to-export path only; dashboard rendering is
  covered by AUTH-012's browser verification and tests, and no rendering code changes.

### Explicit exclusions

- Which of two records wins (R3), general record replacement, and any change to the duplicate key.
- Replacing existing reasons on any record, reordering records, and consolidating or deduplicating existing records.
- BLOCKED-versus-CAUTIONARY reconciliation (Ruling 003 §2 against Contract 001 §5.1).
- Any edit to `export_for_web()` (T1 only calls it), `load_matrix()`, `server.py`, `dashboard.html`,
  `build_legacy_profile()` or `classify*()`.
- Migration or backfill of existing entries; any change to matrix format, ids or `engine_version`; `/clear`.
- Atomic or crash-safe writes, file locking, and corrupt-file handling. (`server.py` builds a plain `HTTPServer`,
  which serves one request at a time; this draft makes no concurrency claim beyond that.)
- Any change to Ruling 003 §6.2 or §6.3, which remain open and owned by that ruling.

### Recorded findings — not authorized, not addressed

R3 (differing reasons) stays undecided. The Ruling 003 §2 / Contract 001 §5.1 mismatch stays unsettled and is
neither relied on nor decided. Reasons are stored as received and unescaped; escaping happens at display, and any
other consumer must escape. AUTH-001, AUTH-002, AUTH-004 and AUTH-005 still have no closure records. The Hypothesis
`filter_too_much` flake remains unfixed.

### Known consequences, stated as rules

- **Line numbers.** The change replaces one line in `mythos_sync.py` after the `else:` of `save_to_matrix()` with a
  longer block. Every governance citation of a line in `mythos_sync.py` after that point shifts by the net lines
  added, and none may be corrected by this authorization. Whether each cited line currently resolves to its
  intended text is not evaluated here. No enumeration is offered.
- **Test count.** The full-discovery count rises by the number of tests in the new file.

### Verification required before the authorized commit lands

- Diff scope per AC9, with function-level mapping of every hunk.
- The pre-fix run of the new file recorded unmodified; then the full suite run, not only the new file.
- Real-matrix hash before and after (AC10).
- No `Co-Authored-By` trailer and no "Generated with Claude Code" line on any commit or the PR.

### Lifecycle and merge gate

Status after issuance: **ISSUED — NOT YET EXERCISED.** Appending this entry and committing on the implementation
branch are not a qualifying exercise. AUTH-013 defines no exercise condition of its own and follows the register's
`Authorization Exercise and Closure` rule: it is exercised and spent on merge to `main`, and a closure record
follows. The issuance authorizes pushing the implementation branch and opening a pull request. It does not
authorize merging, which waits for the operator's explicit approval after his review of CI on Python 3.10,
3.11 and 3.12.

### On `authorizations.md`'s own stated scope

As with AUTH-003 through AUTH-012, this entry archives an operator determination about source code. Its placement
here neither resolves nor presumes the register's jurisdiction over code, which remains open.

### Placement

This entry is appended after the final line of the register as it stood at `ae55bf0` (line 3387), so no
existing line moves. Its position after the Amendment 1 closure section carries no meaning, and it amends
neither.

### AUTH-013 — Closure record

```
Exercise status:        EXERCISED AND SPENT
Landed as:              a77cad6352b712349d7af42a5610ca9989c5b337
Pull request:           #14
Exercise recorded at:   2026-11-03 22:48:31 -0500
```

The first qualifying exercise was the merge of PR #14 into `main`, a merge commit made 2026-11-03T22:35:27-05:00
(GitHub reports `mergedAt` 2026-11-04T03:35:28Z). Under "Authorization Exercise and Closure" §2, that is the first
time any part of the authorized act landed on the authoritative branch. This record was added later; per §4 it
documents an exercise that had already occurred and does not imply AUTH-013 remained operative between the merge
and this recording. GitHub attributes the merge to the account `GodSpeed313`. The merge was made as a merge
commit, not a squash or rebase. It was executed by Claude Code through the GitHub CLI, guarded so that GitHub
would refuse it if the PR head differed from `be2274a0bfa66eeb493d109c15ad2174425ae376`.

**Operator merge authorization (operator statement).** On 2026-11-03 the operator instructed Claude Code, in
session, to merge PR #14 "using a normal merge commit", conditional on six pre-merge checks (remote `main` still at
the expected base; PR open and clean with exactly the three authorized commits in order; PR head matching the
previously reviewed full SHA; all three CI jobs passed on that exact head; only the three authorized files
changed; the implementation confined to the authorized `save_to_matrix()` duplicate branch), and not to squash,
rebase, force-push, modify the PR or introduce attribution trailers. This statement is recorded as made. It is not
independently verifiable from the repository or the evidence directory, and this record does not verify it. Claude
Code ran the six checks before merging; their results are the repository and GitHub evidence recorded below.

Recorded because the merge SHA alone does not identify which reviewed commits were merged:

- Parents of the merge, read from the merge commit object itself: exactly two. First parent
  `ae55bf08937c719685e56dc112f4b772feb12e9e`, the prior `main`. Second parent
  `be2274a0bfa66eeb493d109c15ad2174425ae376`, the PR head, landed unchanged. The merged tree
  (`6c153962d4289af42fb2494b4120933c9236eeac`) is identical to the PR head's tree, so nothing was added by the
  merge itself. The PR carried three commits and no others, in this order:
  `0c53f6722d1337d5e81e952f25de624724b5b202` (the register entry),
  `fb14da83bf0acfb331387f49664cbdd1bd57936a` (the new test file, committed ahead of the fix) and
  `be2274a0bfa66eeb493d109c15ad2174425ae376` (the code change).
- The merge changes exactly three files relative to the prior `main`: `docs/authorizations.md` (appended; the
  register's first 3,387 lines are byte-identical to the prior `main`), `mythos_sync.py` (modified) and
  `test_matrix_reasons_persistence.py` (added). At `a77cad6352b712349d7af42a5610ca9989c5b337` (the merge), the
  two code files have these SHA-256 values: `mythos_sync.py`
  `6fcd9a5b9eeceae24654db1ebb4f2fe7c7346e1aa19d8ec58e84d0f8d86aa124`; `test_matrix_reasons_persistence.py`
  `41fa9781f9359252ffc1c66fbf5023a13abe34dc40cae0749ebcccb4ef701ca0`.
- CI: PR run 41767632660 (`pull_request`, head `be2274a`, the approved head) and push run 41768070083 (`main`, the
  merge commit); `test (3.10)`, `test (3.11)` and `test (3.12)` completed with conclusion `success` in both.
- None of the three PR commits, not the merge commit, and not the PR description carries a `Co-Authored-By`
  trailer or a "Generated with" line, as the operator's attribution instruction directed.

**Automated test results.** In the raw logs of each of the six jobs, the log reports `Ran 46 tests` and
`Ran 317 tests`, each followed by a bare `OK`. No log line reports a failure, an error, a skip, an expected failure
or an unexpected success; the only lines containing the word "skipped" are the name of
`test_t5_resolved_duplicates_are_still_skipped`, whose result is `ok`. Each run's logs contain 21 lines that name
`test_matrix_reasons_persistence` (7 tests, 3 jobs); this record does not tabulate their per-method results from
CI beyond the jobs' overall `OK`.

**Failure and verification evidence, stored outside the repository in
`C:\Users\User\WorldCraft-Evidence\AUTH-013\`:**

| File | Bytes | SHA-256 |
|---|---|---|
| `prefix_failure_run_AUTH013.txt` | 2771 | `7380f0dcc62bb4fff69f66915fa1074eab449d81bd376d5ddf1563ab6242ddd3` |
| `prefix_failure_run_AUTH013_first_attempt_superseded.txt` | 3300 | `d104ac5bb97bff55cc941c27a593eda2c62a23eca694c1da3d4fdb2f6817716b` |
| `post_fix_run_AUTH013.txt` | 2279 | `baa0b1c550decd6a6439ddcdf09817dee54664b74e45db5c8b3ac9ca5c5dc4c7` |

- The pre-fix run was made on 2026-11-03 with `mythos_sync.py` unmodified from the prior `main` and the test file
  not yet committed: 7 tests, `FAILED (failures=2)`. T1 and T7 failed, each on `'reasons' not found` in the seeded
  record; T2 to T6 passed. This is the failure pattern the grant record required.
- The first attempt is kept because it was a different result: T4 and T7 reported errors, caused by defects in the
  test code (T4 asserted a fill it should not have, and T7 indexed a key without first asserting it was present).
  The tests were corrected before they were committed. It is superseded, not hidden.
- The final run was made against the merge commit `a77cad6352b712349d7af42a5610ca9989c5b337`: the seven new tests
  `ok`, 46 core tests `OK`, and 317 tests in full discovery `OK`. The real `containment_matrix.json` had SHA-256
  `3fa4d990c7877b63a5796bf33c43c28a0dc0c66f7c1df91d0279ffcb50fb86ac` before and after that run and before and
  after the pre-fix run.

**Acceptance criteria, as issued.** AC1 to AC7 (T1 to T7): met, with the pre-fix pattern above. AC8 (existing
matrix tests and the full suite on Python 3.10, 3.11 and 3.12 in CI): met. AC9 (diff scope): met, see the next
paragraph. AC10 (real matrix hash unchanged): met. AC11: the manual browser gate was waived by the operator (D7); no
browser acceptance was performed, and T1's export assertion covers the persistence-to-export path only.

**Scope exercised.** Relative to the prior `main`, mapped programmatically, `mythos_sync.py` has one hunk, inside the
`else:` branch of `save_to_matrix()`: one line removed and seventeen added. Compared function by function, no
function in `mythos_sync.py` other than `save_to_matrix()` differs, and the text of `save_to_matrix()` before its
`else:` branch is unchanged. The new test file defines seven tests.

**Excluded surfaces, confirmed untouched by the merge.** The merge changes no path other than the three above. In
particular `server.py`, `dashboard.html`, `modality_classifier.py`, `logic_auditor.py`, `console.py`,
`fusion_engine/`, `fusion_synthesis/`, `.github/`, `test_engine.py` and `test_cautionary_reasons.py` are identical
to the prior `main`. The residuals recorded in the grant record are not addressed by the merge: the case of
differing reasons on two records (R3), general record replacement, the BLOCKED-versus-CAUTIONARY question, and the
other items it lists. No implementation and verification record was appended to the register before the merge; the
PR description and the evidence listed here carry that material.

Per §6, this closure does not amend, broaden, narrow, reinterpret, ratify, or supersede AUTH-013's scope.
AUTH-013's grant record, including its original `Status:` line, its "Lifecycle and merge gate" statement and its
Placement section, is unchanged, and the question of the register's jurisdiction over code remains as the grant
record left it. AUTH-013 holds no remaining implementation authority: it is spent in full under §2, and the §39
release it carried is spent with it. This record authorizes nothing further, including any residual recorded in the
grant record or any future authorization.

## AUTH-014

```
Authorizes:        one single-token edit to dashboard.html::renderGrid(), so that a
                   record whose `modality` is not a string takes the same branch as a
                   null or undefined modality, plus one new top-level test file
Target scope:      dashboard.html::renderGrid(), the `.map()` ternary condition only
                   (`dashboard.html:485`)
                   one new top-level test file: test_dashboard_nonstring_modality.py
Route:             operator issuance (below) -> implement on a dedicated local branch:
                   this entry first, then the test committed before the fix, then the
                   fix -> verify against the acceptance criteria -> pull request ->
                   operator review of CI on Python 3.10, 3.11 and 3.12 -> PR merge on
                   the operator's explicit approval -> closure record
Granted by:        Kevin Brown, operator
Granted at:        2026-11-04 17:42:26 -0500 (machine-clock reading taken when this entry was
                   recorded; see "Grant time")
Basis:             AUTH-007 (the null-modality stub branch in renderGrid(), reused here
                   without alteration); AUTH-010, whose operator statement lists as
                   recorded out-of-scope finding 4 "renderGrid() :495 throws on a truthy
                   non-string modality, blanking the grid on load"
                   (`authorizations.md:2699-2700`, restated at `:2820-2822`) and whose
                   closure record confirms `renderGrid()` was left byte-identical
                   (`authorizations.md:2923-2930`), so the finding was not addressed;
                   FE Requirements §39 (`fusion_engine_requirements_v0.1.md:1397`, as
                   cited by AUTH-013), whose hold is released ONLY for the surface named
                   above
Status:            ISSUED — NOT YET EXERCISED
```

**What this entry is.** Two operator acts and one record, kept separate. **Act 1** is the §39 release: it
removes a prohibition and grants nothing. **Act 2** is the implementation authorization: it grants exactly what
it lists. **This entry** archives both and creates no authority. It lands in the same PR as the fix.

**Grant time.** The issuance message carried the instruction "Granted at: Actual machine-clock time when
recorded." The `Granted at:` value in this entry's header is the machine-clock reading (Eastern Time) taken when
this entry was written. It is the time the grant was recorded at the operator's direction, not the time the
issuance message was composed.

### Operator statement (verbatim)

> I, Kevin Brown (operator), issue AUTH-014 as drafted, with these determinations: line numbers are 485 and 514; this issuance is the explicit approval to edit dashboard.html required by CLAUDE.md, for the renderGrid() ternary condition only; test shape is one method with four subTest values in a new file; browser gate is WAIVED because the change selects between two existing branches without altering either branch's markup, the null stub branch was browser-verified under AUTH-007, and the node harness executes the page's real script; the no-state empty badge remains excluded; route is the PR route with CI on 3.10, 3.11 and 3.12; AC6 applies (no Co-Authored-By, no Generated-with line).

**Issuance record.** The issuance adopts the draft presented in session on 2026-11-04. That draft was not
saved to a file and no hash of it is claimed. The issued text below is that draft with these edits only, which
the operator did not list and which he may reject: the draft banner and bracketed operator placeholders are
removed or filled from the operator statement; `Granted by`, `Granted at`, `Status` and the AC6 and browser-gate
lines are conformed to it; the draft's defect paragraph cited the `.replace()` call at `dashboard.html:496`
and is corrected to `:495`, the line at `51a6986`; the Basis is rewritten from the AUTH-010 text read in full
before issuance; and this paragraph and the Grant time paragraph are added.

### Defect (verified by read-only inspection at `51a6986`; no real matrix was run)

`renderGrid()` (`dashboard.html:485`) routes a record to the stub-card branch only when `f.modality == null`. A
non-string, non-null `modality` (number, boolean, object, array) takes the card branch, and `dashboard.html:495`
calls `f.modality.replace('_',' ')`, which throws `TypeError`. The throw is inside `MATRIX.map(...)`, so one
such record prevents every card from rendering; `loadMatrix()` catches it and shows "Matrix could not be
rendered." `openCase()` already guards this (`dashboard.html:514`).

### Act 1 — §39 release (as issued)

The operator releases FE Requirements §39 "Existing WorldCraft-Visuals code — UNMODIFIED" **only** for the
`.map()` ternary condition in `dashboard.html::renderGrid()` (`dashboard.html:485`). Every other part of §39
remains held, including all other functions and styling in `dashboard.html`, `openCase()`, `loadMatrix()`,
`server.py`, `mythos_sync.py`, `modality_classifier.py` and the successor-contract hold. This issuance is also
the explicit approval to edit `dashboard.html` that the repository `CLAUDE.md` requires, for that condition only.

### Act 2 — Implementation (as issued)

**Change to `dashboard.html:485`**, one token:

```diff
-    grid.innerHTML = MATRIX.map((f, i) => f.modality == null ? `
+    grid.innerHTML = MATRIX.map((f, i) => typeof f.modality !== 'string' ? `
```

Properties, each testable: null and undefined still take the stub branch (`typeof` yields "object" and
"undefined"); a non-string, non-null modality now takes it too; every string modality, including "" and unknown
strings, takes the card branch exactly as before; neither branch is edited, so `.replace()` is reached only with
a string; the stub branch has no `onclick`, matching `openCase()`'s refusal to open a non-string-modality
record. The edit replaces one line with one line, so no line number in the file shifts.

### Act 3 — New file `test_dashboard_nonstring_modality.py` (as issued)

One regression check (a single test method), committed **before** the fix. It reuses `run_dashboard`,
`count_cards`, `split_cards`, `NORMAL_ENTRY` and `MISSING_FILE_MESSAGE` from `test_dashboard_null_modality.py`
without modifying that file (the pattern of `test_dashboard_escaping.py`). It runs `dashboard.html`'s own script
under `node` in a vm with a fake DOM and an in-memory fetch; it reads and writes no `containment_matrix.json`
and fails, never skips, if `node` is absent. For each of four modality values (`42`, `true`, `{"x": 1}`,
`["GROUNDED"]`, via `subTest`) it feeds `[NORMAL_ENTRY, bad]`, where `bad` has a string `fusion_name`, a `state`
and the non-string `modality`, and asserts: (1) the grid contains neither "could not be rendered" nor
`MISSING_FILE_MESSAGE`; (2) `count_cards(grid) == 2`; (3) the normal card contains `onclick` (non-vacuity);
(4) the bad card contains neither `onclick` nor `openCase`.

### Acceptance criteria (as issued)

- **AC1.** The test fails for the non-string-modality defect against unmodified `main` (`51a6986`), with the
  failing output preserved unmodified.
- **AC2.** The test passes for all four values after the fix.
- **AC3.** The full suite passes unchanged on Python 3.10, 3.11 and 3.12 in CI, with the new file included.
- **AC4.** The diff against `51a6986` touches only `dashboard.html` (line 485, one token), the new test file,
  and `docs/authorizations.md` (append only). `openCase()`, styling, `loadMatrix()` and all other code are
  identical to `main`.
- **AC5.** The real `containment_matrix.json` has SHA-256
  `3fa4d990c7877b63a5796bf33c43c28a0dc0c66f7c1df91d0279ffcb50fb86ac` before and after development and testing.
- **AC6.** No `Co-Authored-By` trailer and no "Generated with" line on any commit or the PR.
- **Browser gate: WAIVED by the operator.** His stated grounds: the change selects between two existing branches
  without altering either branch's markup, the null stub branch was browser-verified under AUTH-007, and the node
  harness executes the page's real script. No manual browser acceptance is required or performed. This entry
  does not evaluate those grounds.

### Explicit exclusions

- Any other `dashboard.html` change, any styling change, any edit to `openCase()`.
- `loadMatrix()`, including its load-time patch loop, which calls `f.fusion_name.split(...)` and would throw on a
  non-string `fusion_name` (AUTH-010 finding 2). Neither relied on nor addressed.
- How the stub branch displays a record that has no `state` (it renders an empty badge and class): excluded by
  the operator.
- Any validation or normalization of `modality` in `server.py`, `mythos_sync.py` or the matrix writer.
- Migration of existing matrix entries; any unrelated refactoring; any documentation change beyond this entry.

### Known consequences, stated as rules

- **Line numbers.** None shift (one line replaced by one line).
- **Test count.** The full-discovery count rises by one test method.

### Lifecycle and merge gate

Status after issuance: **ISSUED — NOT YET EXERCISED.** Appending this entry and committing on the
implementation branch are not a qualifying exercise. AUTH-014 defines no exercise condition of its own and
follows the register's `Authorization Exercise and Closure` rule: it is exercised and spent on merge to `main`,
and a closure record follows. The issuance authorizes pushing the implementation branch and opening a pull
request. It does not authorize merging, which waits for the operator's explicit approval after his review of CI
on Python 3.10, 3.11 and 3.12.

### On `authorizations.md`'s own stated scope

As with AUTH-003 through AUTH-013, this entry archives an operator determination about source code. Its
placement here neither resolves nor presumes the register's jurisdiction over code, which remains open.

### Placement

This entry is appended after the final line of the register as it stood at `51a6986` (line 3746), so no
existing line moves.

### AUTH-014 — Closure record

```
Exercise status:        EXERCISED AND SPENT
Landed as:              96c80be2ed2cd9de61240f9b5d9caecfc2eb7a82
Pull request:           #15
Exercise recorded at:   2026-11-04 18:00:38 -0500
```

The first qualifying exercise was the merge of PR #15 into `main`, a merge commit made 2026-11-04T17:53:21-05:00
(GitHub reports `mergedAt` 2026-11-04T22:53:21Z). Under "Authorization Exercise and Closure" §2, that is the first
time any part of the authorized act landed on the authoritative branch. This record was added later; per §4 it
documents an exercise that had already occurred and does not imply AUTH-014 remained operative between the merge
and this recording. GitHub attributes the merge to the account `GodSpeed313`. The merge was made as a merge
commit, not a squash or rebase, and the implementation branch was not deleted. It was executed by Claude Code
through the GitHub CLI as `gh pr merge 15 --merge --match-head-commit dfa37bc571d92dc8fd30942539fae57c734bba20`,
so that GitHub would refuse it if the PR head differed from that SHA. Immediately before it ran, the remote
`main` and the PR head were rechecked against the expected values. The command printed no output; the merge was
confirmed afterwards from GitHub's PR state (`MERGED`, merge commit `96c80be2ed2cd9de61240f9b5d9caecfc2eb7a82`).

**Operator merge authorization (operator statement).** On 2026-11-04 the operator instructed Claude Code, in
session, in these words: "I, Kevin Brown (operator), approve merging PR #15 using a normal merge commit, strictly
conditional on the checks below." and "This approval is limited to merging the already-reviewed AUTH-014
implementation. It does not authorize additional code changes, closure-record publication, or unrelated work."
The conditions were: remote `main` at `51a6986358783dd61811d91fc55174bb653dcde5`; the expected PR head
unchanged and the three reviewed commits the only commits in the PR; the PR open, not merged, mergeable and based
on that `main`; CI run 41927819397 successful on the exact head for Python 3.10, 3.11 and 3.12; the PR containing
exactly the register issuance, the regression test and the one-line repair, with the containment matrix
unchanged; a normal merge commit pinned to the head, with no squash, rebase, force push or `--delete-branch`.
This statement is recorded as made. It is not independently verifiable from the repository or the evidence
directory, and this record does not verify it. Claude Code ran the checks before merging; their results are the
repository and GitHub evidence recorded below. This closure record was written under a separate, later
instruction of the operator.

Recorded because the merge SHA alone does not identify which reviewed commits were merged:

- Parents of the merge, read from the merge commit object itself: exactly two. First parent
  `51a6986358783dd61811d91fc55174bb653dcde5`, the prior `main`. Second parent
  `dfa37bc571d92dc8fd30942539fae57c734bba20`, the PR head, landed unchanged. The merged tree
  (`4744ff622c32d83e82012c1776933760e5bb9957`) is identical to the PR head's tree, so nothing was added by the
  merge itself. The PR carried three commits and no others, in this order:
  `c9b2c1b87f1e1785e18c9f2e9c268dfbe51da5a3` (the register entry),
  `d998c5f3a2d4aeb482ba9b2fd4bc796fc7eb3bb3` (the new test file, committed ahead of the fix) and
  `dfa37bc571d92dc8fd30942539fae57c734bba20` (the code change).
- The merge changes exactly three files relative to the prior `main`, 226 insertions and 1 deletion in all:
  `dashboard.html` (modified, 1 insertion, 1 deletion), `docs/authorizations.md` (appended, 145 insertions; the
  register's first 3,746 lines are byte-identical to the prior `main`) and `test_dashboard_nonstring_modality.py`
  (added, 80 insertions). At `96c80be2ed2cd9de61240f9b5d9caecfc2eb7a82` (the merge), the two code files have these
  SHA-256 values: `dashboard.html`
  `6110f7a84b683bd72ddd76aeca1f1682979358e8c951bd122ac64d4bd9342d88`; `test_dashboard_nonstring_modality.py`
  `f8af8298872955a00042b7c4e378f36affb217e49d773853d4c4371996e701c6`.
- CI, PR run: run 41927819397 (`pull_request`, head `dfa37bc571d92dc8fd30942539fae57c734bba20`, the approved
  head), workflow "Python application",
  https://github.com/GodSpeed313/WorldCraft-Visuals/actions/runs/41927819397, status `completed`, conclusion
  `success`. Jobs: `test (3.10)` (job 126916759846), `test (3.11)` (job 126916760131) and `test (3.12)`
  (job 126916760161), each `completed` with conclusion `success`.
- CI, post-merge run: run 41929152176 (`push`, `main`, head `96c80be2ed2cd9de61240f9b5d9caecfc2eb7a82`, the
  merge commit), workflow "Python application",
  https://github.com/GodSpeed313/WorldCraft-Visuals/actions/runs/41929152176, status `completed`, conclusion
  `success`. Jobs: `test (3.12)` (job 126921304531), `test (3.10)` (job 126921304862) and `test (3.11)`
  (job 126921304882), each `completed` with conclusion `success`. The run was `queued` when first observed, and
  it was read only after it had completed.
- None of the three PR commits, not the merge commit, and not the PR description carries a `Co-Authored-By`
  trailer or a "Generated with" line, as the operator's attribution instruction (AC6) directed.

**Automated test results.** In the raw logs of each of the six jobs, the log reports `Ran 46 tests` and
`Ran 318 tests`, each followed by a bare `OK`. No log line reports a failure or an error; the only line in each job
log containing the word "skipped" is the name of `test_t5_resolved_duplicates_are_still_skipped` (an AUTH-013
test), whose result is `ok`. Each job's log names `test_non_string_modality_does_not_blank_the_grid`; this record
does not tabulate its per-subTest results from CI beyond the jobs' overall `OK`.

**Failure and verification evidence, stored outside the repository in
`C:\Users\User\WorldCraft-Evidence\AUTH-014\`:**

| File | Bytes | SHA-256 |
|---|---|---|
| `C:\Users\User\WorldCraft-Evidence\AUTH-014\prefix_fail.txt` | 5074 | `1476caaf1075696dcb61617bdaa931fdeeaabf80ef776940cb1971ba15cae73d` |
| `C:\Users\User\WorldCraft-Evidence\AUTH-014\postfix_pass.txt` | 367 | `d83f905a5d58f0c9497dbfd5f0db856d0844cd84cda732bb4476c3d41ffa72fb` |

Each file was copied byte for byte from its original in the session scratchpad; the copy and the original have
the same size and SHA-256 and compared identical with `cmp`. Neither is committed to the repository.

- The pre-fix run was made on 2026-11-04 with `dashboard.html` unmodified from the prior `main` and the test file
  not yet committed: one test method, `Ran 1 test`, `FAILED (failures=4)`. All four subTests (`number`, `boolean`,
  `object`, `array`) failed on `assertNotIn(RENDER_FAILURE_MESSAGE, grid)`, the grid containing "Matrix could not
  be rendered." and `<code>f.modality.replace is not a function</code>`. This is the failure the grant record
  required, and it is the defect itself, not a defect in the test.
- The post-fix run was made after the one-token edit and before it was committed: `Ran 1 test`, `OK`.
- A full-discovery run (`python -m unittest discover -p "test_*.py"`) on the working tree with the edit applied
  reported `Ran 318 tests`, `OK`. The real `containment_matrix.json` had SHA-256
  `3fa4d990c7877b63a5796bf33c43c28a0dc0c66f7c1df91d0279ffcb50fb86ac` before and after the development and test
  runs, and again when the merge was verified. The file is not tracked by git, so this is a local observation, not
  repository evidence. The CI steps `python fantasy_kingdom_generator.py` and `python mythos_sync.py` were not run
  locally, because `mythos_sync.py` can persist into `containment_matrix.json`.

**Acceptance criteria, as issued.** AC1 (pre-fix failure for the intended defect): met, 4 of 4, as above. AC2
(post-fix pass for all four values): met. AC3 (full suite on Python 3.10, 3.11 and 3.12 in CI): met, in both the
PR run and the post-merge run. AC4 (diff scope): met, see the next paragraph. AC5 (real matrix hash unchanged):
met. AC6 (no `Co-Authored-By` trailer or "Generated with" line): met. Browser gate: waived by the operator on the
grounds stated in the issuance; no browser acceptance was performed, and this record does not evaluate those
grounds. The node-harness test covers the behaviour of the page's real script with a fake DOM only.

**Scope exercised.** Relative to the prior `main`, `dashboard.html` differs in exactly one line of 728, line 485,
inside `renderGrid()`: `f.modality == null ?` became `typeof f.modality !== 'string' ?`. Compared function by
function, the text of `openCase()`, `loadMatrix()`, `esc()` and `modalityToken()` is identical, and no line number
in `dashboard.html` shifted (728 lines before and after). The new test file defines one test method with four
subTest values.

**Excluded surfaces, confirmed untouched by the merge.** The merge changes no path other than the three above.
In particular `server.py`, `mythos_sync.py`, `modality_classifier.py`, `logic_auditor.py`, `console.py`,
`fusion_engine/`, `fusion_synthesis/`, `.github/` and every existing test file are identical to the prior `main`.
The items AUTH-014's entry excludes are not addressed by the merge: the display of a record with no `state`
(an empty badge and class), the `loadMatrix()` `fusion_name.split` residual, any validation of `modality` in
`server.py`, `mythos_sync.py` or the matrix writer, and the other out-of-scope findings recorded under AUTH-010.
No implementation and verification record was appended to the register before the merge; the PR description and
the evidence listed here carry that material.

Per §6, this closure does not amend, broaden, narrow, reinterpret, ratify, or supersede AUTH-014's scope.
AUTH-014's grant record, including its original `Status:` line, its "Lifecycle and merge gate" statement and its
Placement section, is unchanged, and the question of the register's jurisdiction over code remains as the grant
record left it. AUTH-014 holds no remaining implementation authority: it is spent in full under §2, and the §39
release it carried is spent with it. This record authorizes nothing further, including any residual recorded in
the grant record or any future authorization.

---

## AUTH-015

```
Authorizes:        a new, self-contained package `fusion_viewer/` that builds a static
                   single-file HTML viewer for the existing AUTHORED fusion cards (Path A),
                   plus this entry. All implementation files are new.
Target scope:      fusion_viewer/__init__.py
                   fusion_viewer/viewmodel.py
                   fusion_viewer/build.py
                   fusion_viewer/template.html
                   fusion_viewer/tests/            (new tests, and a node test harness)
                   docs/authorizations.md          (this one append-only entry)
Route:             operator issuance -> implement on a feature branch -> verify against the
                   acceptance criteria -> pull request. NOT merged by the implementer; the
                   PR merge and any closure record are separate acts on the operator's
                   approval.
Granted by:        Kevin Brown, operator
Granted at:        2026-11-18 19:12:14 -0500 (machine-clock reading taken when this entry was
                   recorded, not the time the issuance message was composed)
Basis:             the operator's Phase 0 read-only inventory request and its report
                   (session 2026-11-18); AUTH-011, whose package and data this viewer reads
                   without modifying; the operator's baseline run at 19:02 on `main` @
                   `02a249f` (fusion_synthesis 104 tests OK, fusion_engine 51 tests OK)
Status:            ISSUED — EXERCISED IN A PULL REQUEST, NOT MERGED
```

**What this entry is.** A record of an operator authorization. It creates no authority beyond what
the operator's issuance message granted, and it is not a signature. The issuance message is in
the session transcript. It is summarized here, not quoted: this entry makes no claim to be a
verbatim copy of it.

**What the viewer is.** A page that lets a user pick two of the six existing characters and view the
existing authored card for that pair, or the text "Not yet synthesized — no authored result exists
for this pair." when none exists. Pairs are unordered. Cards come unmodified from the existing
`load_library` -> `assemble_card` -> `finalize` path and equal the approved golden JSON. The page
shows a one-line status summary and a collapsed status-details section that separates authored
provenance, mechanical checks (including the number of activation conditions evaluated),
independent-validation status, experimental status, emergent-ability provenance and leak-check
limits. Where the data has no value, the page says "not recorded". It never presents `COMPATIBLE`
as proof of emergence and states that it displays authored content only.

### This authorization does NOT authorize

- Path B: any live synthesis, any model or API call, or any reuse of the IMP-001 M2 authorization.
  No live-synthesis control exists on the page.
- Any edit to `server.py`, `dashboard.html`, `fusion_synthesis/`, `fusion_engine/`, `proposer/`,
  authored character or pair data, golden snapshots, `.gitignore`, any other existing tracked file,
  the sealed IMP-001 M2 evidence, or the two untracked scratch notes.
- Committing generated HTML. `fusion_viewer/build.py` writes only to an explicit `--out` path and
  refuses a path inside the repository tree.
- Any change to the IMP-001 M2 official verdict, any governance ruling, or any release of the FE
  §39 hold: no existing code file is modified, so none is needed.
- Authoring new fusion cards, characters or pairs.
- Merging the pull request.

### Implementation and verification record (written before the merge; the PR carries the evidence)

- `fusion_synthesis` 104 tests OK and `fusion_engine` 51 tests OK, run after the implementation, as
  at the baseline. The new `fusion_viewer` tests: 45, all OK. CI-style discovery
  (`unittest discover -p "test_*.py"`, listed without running) finds all 45 among 513 discovered
  tests with no import failures.
- Five mutation checks (a card marked independently validated, an asymmetric pair lookup, an
  `innerHTML` sink in the page, details open by default, a headline that leaks the
  evaluated-conditions count) were each caught by the new tests.
- Two builds from identical inputs were byte-identical. The real `containment_matrix.json` had the same
  SHA-256 before and after the work.
- The built page was opened in Chrome with an authored pair and an unauthored pair: the
  expected card and the missing-result text were shown, and the page made no network request of
  its own. Google Fonts are the only external resource the page may request, and the page is
  fully usable without them.
- Not verified: the page at phone width in a real browser. The responsive rules are CSS only and
  were not exercised at a narrow viewport.

Per the register's standing rule, this entry authorizes only what it names. It does not amend,
broaden or reinterpret any other entry or document.

### AUTH-015 closure

**Status: SPENT AND CLOSED.** Merged as `8737ea3` (PR #21, 2026-11-19 00:21:30 UTC, per GitHub).
**Suite:** the operator ran the full suite on `main`: 513 tests OK (operator-reported; not re-run for this record).
**Recorded:** 2026-11-18 19:30:07 -0500 (machine clock).

AUTH-015 is exercised in full and holds no remaining authority. This record authorizes nothing further. The entry's earlier "NOT MERGED" status line is superseded by this record, not edited.

---

## AUTH-016

```
Authorizes:        a Parent-to-Fusion Comparison block in `fusion_viewer/`: on an authored card's
                   page, a three-column trait comparison (Parent A / fused result / Parent B) and
                   a slot-by-slot appearance comparison, built only from existing authored data,
                   plus this entry. No new data, no new files outside the viewer package.
Target scope:      fusion_viewer/viewmodel.py
                   fusion_viewer/template.html
                   fusion_viewer/tests/            (new test_comparison.py; harness.js extended)
                   docs/authorizations.md          (this one append-only entry)
Route:             operator issuance -> implement on a feature branch -> verify against the
                   acceptance criteria -> pull request. NOT merged by the implementer; the
                   PR merge and any closure record are separate acts on the operator's
                   approval.
Granted by:        Kevin Brown, operator
Granted at:        2026-11-21 (the operator's approval message of this date; the machine-clock
                   reading when this entry was recorded is 2026-11-21 23:29:20 -0500)
Basis:             the operator's read-only feature assessment request and its report
                   (session 2026-11-21); AUTH-015, whose package this work extends without
                   changing its behavior; baseline `origin/main` @ `dbd520b`
Status:            ISSUED — EXERCISED IN A PULL REQUEST, NOT MERGED
```

**What this entry is.** A record of an operator authorization. It creates no authority beyond what
the operator's approval message granted, and it is not a signature. The message is in the session
transcript and is summarized here, not quoted.

**What the feature is.** For an authored pair, the page shows, after the fusion summary, a
comparison panel. Traits: one row per parent property, the parent's trait in its own column and the
authors' outcome (inherited, transformed, complementary, not carried), result text and reason in the
fused column. Appearance: one row per slot with Parent A's descriptor, the fused descriptor and
Parent B's descriptor, the slot's authored origin, its authored parent links and any authored
design change. The panel also lists the fused ability's direct ancestors and the card's ancestry.
Every outcome, reason, parent link and design change is copied from the card. The only computed
value is a tally of outcome labels, which the page marks as computed. A slot authored as "new" is
labelled as such; the page does not attribute it to either parent's slot. The page states that the
labels are the authors' own and that it does not measure how much of a trait carried over.

**Operator amendments, as granted.** (1) Parent traits and ancestry display human-readable names
("Name (Character)"), with raw ids only as secondary lines. A name is taken from the authored
character files or the card; an id with no known name keeps the raw id and no name is invented.
(2) The acceptance check includes a phone-width browser check of the new block; layout problems
found there are reported, not fixed in this pull request.

### This authorization does NOT authorize

- Any edit to `fusion_synthesis/`, `fusion_engine/`, `proposer/`, authored character or pair data,
  golden snapshots, `server.py`, `dashboard.html`, `.gitignore`, `fusion_viewer/build.py`, any other
  existing tracked file, the sealed IMP-001 M2 evidence, or the two untracked scratch notes.
- Any model, network or API call, live synthesis, or reuse of the IMP-001 M2 authorization.
- Committing generated HTML.
- Any inference of lineage, inheritance or emergence not already recorded in the card.
- Any fusion validator work, any schema or field change (including any source, ownership or
  licensing classification), any change to existing page behavior beyond adding the block.
- Merging the pull request.

### Implementation and verification record (written before the merge; the PR carries the evidence)

- Viewer tests: 63 passed (45 existing + 18 new), 150 subtests. Full discovery
  (`unittest discover -p "test_*.py"`): 531 tests OK, no import failures.
- Nine mutation checks, each caught by the new tests: a mislabelled outcome, a dropped slot, a
  "new" slot given a parent slot, a raw id as a label, an invented name for an unknown id, the
  reason hidden on the page, an `innerHTML` sink, an unlabelled tally, and a dropped design change.
- Two builds from identical inputs were byte-identical (sha256 `0c44738a…99aa98`, 170,033 bytes).
- Golden snapshots, character and pair data: no diff against `dbd520b`.
- Browser check (Chrome, local static server on 127.0.0.1, since stopped): at desktop width the
  panel showed 12 trait rows and 7 slot rows with three columns. At a 390 px viewport (the page
  loaded in a 390 px frame, because the browser window would not resize) the panel collapsed to one
  column, column headings were replaced by per-cell labels, empty cells were hidden, and the page
  had no horizontal overflow.
- Limitations: the 390 px check used a frame, not device mode on a real phone. At that width the
  secondary text (descriptions and ids) is small and low-contrast, inherited from the existing
  `.meta` style; it was not changed here. Only five cards exist, so the comparison covers five pairs.
  Outcome labels are the authors' and are not independently validated.

Per the register's standing rule, this entry authorizes only what it names. It does not amend,
broaden or reinterpret any other entry or document.

---

### AUTH-016 closure

**Status: AUTH-016 SPENT AND CLOSED.** Merged as `5294d44` (PR #23, merge commit, 2026-11-22 04:36:24 UTC, per GitHub).
**Suite:** the implementer ran the full suite on `main` at `5294d44`: 531 tests OK.
**Recorded:** 2026-11-21 23:55:49 -0500 (machine clock).

AUTH-016 is exercised in full and holds no remaining authority. This record authorizes nothing further. The entry's earlier "NOT MERGED" status line is superseded by this record, not edited.

---

## AUTH-017

```
Authorizes:        an Original Character Authoring slice in `fusion_viewer/`: a character
                   template file; a checker command `python -m fusion_viewer.character_check`;
                   a `--characters-dir <folder>` option on `python -m fusion_viewer.build` that
                   loads user-owned character files from outside the repository and shows them
                   in the viewer; a viewer-side ownership label (original, public_domain,
                   third_party_ip, licensed; "not recorded" when absent); plus the AUTH-016
                   closure record above and this entry. A file-based workflow, not a graphical
                   character creator.
Target scope:      fusion_viewer/viewmodel.py
                   fusion_viewer/build.py
                   fusion_viewer/template.html
                   fusion_viewer/character_check.py              (new)
                   fusion_viewer/original_character_template.json (new)
                   fusion_viewer/tests/                          (new tests, extended harness)
                   docs/authorizations.md                        (AUTH-016 closure + this entry, append-only)
Route:             operator issuance -> implement on a feature branch -> verify against the
                   acceptance criteria -> pull request. NOT merged by the implementer; the
                   PR merge and any closure record are separate acts on the operator's
                   approval.
Granted by:        Kevin Brown, operator
Granted at:        2026-11-21 (the operator's approval message of this date; the machine-clock
                   reading when this entry was recorded is 2026-11-21 23:55:49 -0500)
Basis:             the operator's read-only Mode 2 evaluation request and its report
                   (session 2026-11-21); AUTH-015 and AUTH-016, whose package this extends;
                   baseline `origin/main` @ `5294d44`
Status:            ISSUED — EXERCISED IN A PULL REQUEST, NOT MERGED
```

**What this entry is.** A record of an operator authorization. It creates no authority beyond what
the operator's approval message granted, and it is not a signature. The message is in the session
transcript and is summarized here, not quoted.

**How validation works.** The viewer does not validate characters itself. For each run it makes a
temporary copy of the complete `fusion_synthesis/data/` directory, adds the user's file(s), removes
the viewer-side `ownership` field from the copy only, and calls the existing
`fusion_synthesis.loader.load_library` on the copy. Failures are attributed by staging: the
repository data alone, then each user file in its own temporary library, then all files that passed
together in one more library. A failure only the combined run shows is reported as a conflict
between the files involved. Every temporary directory is removed on exit, including on failure.
The user's folder is only read. `ownership` is checked against the four values and kept beside its
file; it is the file author's own statement and is never inferred or verified. The page shows it
with a note that it is self-declared. Existing characters show "not recorded" and are unchanged.
Ownership code and data reach the page only in a build that uses `--characters-dir`; any other
build is byte-identical to the baseline (sha256 `0c44738a…99aa98`, 170,033 bytes).

### This authorization does NOT authorize

- Any edit to `fusion_synthesis/` (including `schema.py` and `loader.py`), `fusion_engine/`,
  `proposer/`, authored character or pair data, or golden snapshots.
- Any model, network or API call, or reuse of the IMP-001 M2 authorization.
- Authoring pairs, fusions or golden files for original characters, or adding an original character
  to the repository's `data/`.
- Backfilling `ownership` on existing characters.
- Committing a user's characters or generated HTML, or writing to the user's character directory.
- Any verification or enforcement of ownership claims.
- Touching the two untracked scratch notes, or merging the pull request.

### Implementation and verification record (written before the merge; the PR carries the evidence)

- Tests: viewer 105 passed (63 existing + 42 new), 180 subtests; full discovery
  (`unittest discover -p "test_*.py"`) 573 tests OK (531 existing + 42 new).
- Mutation checks: fourteen rules were each broken in turn and each break was caught by a test
  (ownership value not validated; ownership inferred when absent; ownership not stripped from the
  temporary copy; combined run skipped; temporary directory not removed; BOM not explained; writes
  into the user folder; overwrite of an existing character not refused; extension lines kept in the
  default page; existing characters labelled original; self-declaration note dropped; characters
  folder inside the repository accepted; declared ownership lost on the way to the page; a failing
  file not failing the build).
- Default build: byte-identical to the baseline (sha256 `0c44738a…99aa98`, 170,033 bytes), and
  two builds with user characters were byte-identical to each other.
- End-to-end demo: the template was copied to `ember_quill.json` and filled in as a new original
  character; the checker reported OK; the viewer was built with `--characters-dir`; in Chrome
  (local static server on 127.0.0.1, since stopped) the character showed a tile and a source panel
  reading "Ownership: original (self-declared by the character file; not verified)", and was
  "Not yet synthesized" against each of the six existing characters, which showed
  "Ownership: not recorded".
- **Deviation to review: the loader's duplicate-name rule cannot be reached through staging.**
  `load_library` checks that a file's stem equals its character's slug before it checks for a
  duplicate name, so a second file for an existing name always fails the file-name rule, and the
  duplicate-name message is never produced. The loader's file-name rule rejects a copy under another
  file name. A user file with the same file name as an existing character file, or two user files
  with the same file name, cannot be placed in one temporary directory at all, and the loader never
  sees that clash. `character_check.py` therefore refuses those two cases itself, before the loader
  runs, with a message naming both files. That guard is the only rule it adds; it duplicates no
  loader rule, and it is the only way the "collision between two user files" case can appear (only
  in the combined run, with files from two folders). If the operator regards this as the
  "cannot reproduce an existing check" stop condition, the pull request is not to be merged.
- Other limits: the checker refuses a `--characters-dir` inside the repository tree (an addition to
  the approved text, matching the output-path rule). Only one-folder, `*.json`, non-recursive loading
  is supported. A file whose JSON cannot be read has no readable ownership, so its ownership is not
  checked until it parses. Pairs with an original character are never authored here.

Per the register's standing rule, this entry authorizes only what it names. It does not amend,
broaden or reinterpret any other entry or document.

---

### AUTH-017 closure

**Status: AUTH-017 SPENT AND CLOSED.** Merged as `880fe18` (PR #24, merge commit, 2026-11-22 05:06:15 UTC, per GitHub).
**Suite:** the implementer ran the full suite on `main` at `880fe18`: 573 tests OK; the `main` CI runs on `880fe18` and `5294d44` both concluded `success` (per GitHub, read 2026-11-22).
**Recorded:** 2026-11-22 23:54:08 -0500 (machine clock).

AUTH-017 is exercised in full and holds no remaining authority. This record authorizes nothing further. The entry's earlier "NOT MERGED" status line is superseded by this record, not edited.

---

## AUTH-018

```
Authorizes:        An External Authored Pair slice in `fusion_viewer/`: the build and the checker
                   accept authored fusion pair files from the same outside folder as user
                   characters, classify each file by its `schema` field, stage each pair with the
                   characters it names, validate with the existing loader, and show the fusion in
                   the viewer as an authored card with the parent-to-fusion comparison panel; plus
                   the AUTH-017 closure record above and this entry. Makes Red Mashenclad, Astra
                   Mashenclad and Coda Mashenclad visible and correctly connected. It does NOT make
                   Coda usable as a fusion parent.
Target scope:      fusion_viewer/build.py                  (documentation text only)
                   fusion_viewer/character_check.py
                   fusion_viewer/viewmodel.py
                   fusion_viewer/template.html             (not changed)
                   fusion_viewer/tests/                    (new tests)
                   docs/authorizations.md                  (AUTH-017 closure + this entry, append-only)
Route:             operator issuance -> implement on a feature branch -> verify against the
                   acceptance criteria -> pull request. NOT merged by the implementer; the PR merge
                   and any closure record are separate acts on the operator's approval.
Granted by:        Kevin Brown, operator
Granted at:        2026-11-22, Eastern Time (the operator's approval message of this date; the
                   machine-clock reading when this entry was recorded is 2026-11-22 23:54:08 -0500)
Basis:             the operator's read-only Mode 2 fusion evaluation and its report (session
                   2026-11-22), option (b) chosen; AUTH-015, AUTH-016 and AUTH-017, whose package
                   this extends; baseline `origin/main` @ `880fe18`
Status:            ISSUED — EXERCISED IN A PULL REQUEST, NOT MERGED
```

**What this entry is.** A record of an operator authorization. It creates no authority beyond what the
operator's approval message granted, and it is not a signature. The message is in the session transcript
and is summarized here, not quoted. The approval was "as drafted in the evaluation" with three amendments,
all recorded below as part of the authorization.

**The three amendments.**
1. *No absolute local path in the page.* For an external source the status block shows only the folder's
   NAME (or the generic label "External folder"). The full filesystem path, the home directory and other
   private directory information never reach the generated HTML. An automated test asserts this.
2. *Accurate status for an external card.* The page states that the card is manually authored, was
   validated by the existing library loader, and has no operator-approved golden snapshot. The golden
   equivalence claim is not displayed for external cards. Repository cards keep their status text byte
   for byte.
3. *Kind by schema.* A file is an authored fusion pair only when its `schema` is exactly
   `fusion-synthesis-pair/1` (and a character only when it is exactly `fusion-synthesis-character/1`).
   The file name, including a `__` in it, is never used. Any other value is refused with a message that
   names the file.

### This authorization does NOT authorize

- Any edit to `fusion_synthesis/` (including `schema.py`, `loader.py`, the leak check and `data/`),
  `fusion_engine/` or `proposer/`; any schema change.
- Committing the Mashenclad files, any pair file or generated HTML to the repository, or modifying the
  four source files in the operator's folder.
- Any golden snapshot; any model, network or API call; live synthesis.
- Any `ownership` value, inference or backfill. Red, Astra and Coda show "not recorded".
- Coda as a fusion parent, or a `coda_mashenclad.json`. Coda is an authored fusion card only.
- Touching the two untracked scratch notes, or merging the pull request.

### Implementation and verification record (written before the merge; the PR carries the evidence)

- **Tests.** Viewer 139 passed (105 existing + 34 new); full discovery (`unittest discover -p "test_*.py"`)
  607 tests OK (573 existing + 34 new). No existing test was edited.
- **Mutation checks.** Thirteen rules were each broken in turn and each break was caught by a test: kind
  taken from the file name; unknown schema accepted; pair staged without its characters; a pair allowed to
  replace an existing repository pair; a pair authored in both orders not detected; pairs checked despite a
  character conflict; the combined pair stage skipped; external status identical to the repository text;
  a full path put in the page; a golden-equivalence claim added; the "no golden snapshot" statement
  dropped; repository cards given the external text; a pair not reported as a pair. (The combined-pair
  stage was first missed; a test was added and the break was then caught.)
- **Default build.** Byte-identical to the baseline (sha256 `0c44738a…99aa98`, 170,033 bytes). The
  template is unchanged.
- **Real folder.** With the operator's four files: the checker passed the two characters and the pair;
  the build wrote a page of 208,304 bytes (sha256 `615752e9…44bbc6`) outside the repository. Counts from
  the viewer's data: 8 characters, 28 unordered pairs, 6 authored cards, and "Coda Mashenclad" is a card,
  not a character. The four source files' SHA-256 values were identical before and after.
- **Browser.** In Chrome (a local static server on 127.0.0.1, since stopped) Red then Astra, and Astra then
  Red, each resolved to "Coda Mashenclad". The comparison panel showed "Parent A · Red Mashenclad",
  "Fused · Coda Mashenclad" and "Parent B · Astra Mashenclad". The status details read as amendment 2
  requires and gave the source as "External folder (mashenclad)". A scan of the real page found no
  drive-letter path, user-directory path or temporary-directory name. Every other pair read
  "not yet synthesized". The page-script tool failed in the session, so the selections were made with
  clicks; the screenshots are in the session, not in the repository.

**Behavior and limits to review.**
- **A character file with a missing or wrong `schema` now fails in the checker, with the checker's
  message, before the loader sees it.** Before this change the loader's message was shown. The rule is
  amendment 3's, and no existing test depended on the old wording. A file whose JSON cannot be read has no
  readable schema, so it is still passed to the loader as a character and the loader reports the cause.
- A pair is checked against the characters that passed on their own. If a character file fails, a pair
  that needs it also fails and names its own file ("no character card named …"); if two character files
  conflict with each other, pairs are reported as not checked.
- A pair authored in both orders (A x B and B x A) is reported by the checker, naming both files, instead of
  only at build time. The viewer's own rule is unchanged.
- No pair file is placed in the repository, so no golden file exists for the external card; the viewer
  builds it with the same assemble and finalize path as every other card.
- The test pair is a renamed copy of an authored repository pair, made at run time; no private file is read
  by any test.
- `build.py` changed in its documentation text only.

Per the register's standing rule, this entry authorizes only what it names. It does not amend, broaden or
reinterpret any other entry or document.

---

### AUTH-018 closure

**Status: AUTH-018 SPENT AND CLOSED.** Merged as `2e0705c` (PR #25, merge commit, 2026-11-23 04:59:37 UTC, per GitHub).
**Suite:** the implementer ran the full suite on `main` at `2e0705c`: 607 tests OK; the `main` CI run on `2e0705c` concluded `success` (per GitHub, read 2026-11-24).
**Recorded:** 2026-11-24 21:02:01 -0500 (machine clock).

AUTH-018 is exercised in full and holds no remaining authority. This record authorizes nothing further. The entry's earlier "NOT MERGED" status line is superseded by this record, not edited.

---

## AUTH-019

```
Authorizes:        An Authored Fusion Promotion slice in `fusion_viewer/`. A character file in the
                   operator's external folder may carry a viewer-side field `fusion_origin`
                   ({"pair": "<pair slug>"}) recording the authored fusion pair it was written from.
                   The field is shape-checked when the file is read and removed from the staged copy
                   before the existing strict loader sees it, as `ownership` is. After every file has
                   been loaded together, the checker compares the profile with the named pair (the
                   seven appearance slots and the ability's name and description, word for word), and
                   the viewer states, in the status text of any card that has a promoted parent, that
                   the profile is recorded from that pair and what was compared. Also records the
                   AUTH-018 closure above and this entry.
Target scope:      fusion_viewer/character_check.py   (_Prepared, _prepare, check_files, load_view,
                                                       checker output, module text, one new
                                                       origin-stage function)
                   fusion_viewer/viewmodel.py         (build_status, build_view, one new text constant)
                   fusion_viewer/tests/test_promotion.py (new; synthetic fixtures only)
                   fusion_viewer/build.py             (documentation text only)
                   fusion_viewer/template.html        (NOT changed)
                   docs/authorizations.md             (AUTH-018 closure + this entry, append-only)
Route:             operator issuance -> feature branch from `2e0705c` -> verify against the
                   acceptance criteria -> pull request. NOT merged by the implementer; the PR merge
                   and any closure record are separate acts on the operator's approval.
Granted by:        Kevin Brown, operator
Granted at:        2026-11-24 20:58 America/New_York (the operator's issuance message of this date; the
                   machine-clock reading when this entry was recorded is 2026-11-24 21:02:01 -0500)
Basis:             AUTH-016, AUTH-017 and AUTH-018, whose package this extends; the read-only AUTH-019
                   review of 2026-11-24 and the operator's five decisions on it (summarized below);
                   baseline `origin/main` @ `2e0705c`; FE Requirements §39
                   (`docs/fusion_engine_requirements_v0.1.md:1397`), released ONLY as stated in Act 1
Status:            ISSUED — EXERCISED IN A PULL REQUEST, NOT MERGED
```

**What this entry is.** Two operator acts and one record, kept separate. **Act 1** is the §39 release: it
removes a prohibition and grants nothing. **Act 2** is the implementation authorization below: it grants exactly
what it lists. **This entry** archives both and creates no authority. It lands in the same PR as the change.

### Operator statement (verbatim)

> §39 RELEASE (Act 1) — ISSUED.
> I release FE Requirements §39 as written in your drafted release text, with one amendment: add `fusion_viewer/build.py` (documentation text only) to the released surfaces, matching AUTH-019's target scope. Everything else in the release text stands as drafted. This release removes a prohibition and grants nothing.
> Released by: Kevin Brown (operator)
> Released at: 2026-11-24 20:58 America/New_York
>
> AUTH-019 (Act 2) — ISSUED as drafted, with the decisions summary accepted as written.
> Granted by: Kevin Brown (operator)
> Granted at: 2026-11-24 20:58 America/New_York
> Proceed: branch from 2e0705c, implement against R1–R8 and acceptance criteria 1–16, open the PR, do not merge. Stop on any stop condition.

**Issuance record.** The issuance adopts the draft presented in session on 2026-11-24. That draft was not saved
to a file and no hash of it is claimed. The issued text below is that draft with the operator's one listed
amendment (`fusion_viewer/build.py`, documentation text only, added to the released surfaces in Act 1) and
these edits only, which the operator did not list and which he may reject: the draft's `<operator fills>`
fields are filled from the operator statement; the bracketed line standing for Act 1 is replaced by the Act 1
text as issued; the fixed text of the AUTH-018 closure and this header carry the machine-clock reading taken
when they were written; and this paragraph and the operator statement above are added.

### Act 1 — §39 release (as issued)

The operator releases FE Requirements §39 "Existing WorldCraft-Visuals code — UNMODIFIED"
(`docs/fusion_engine_requirements_v0.1.md:1397`) **only** for these surfaces, and only for the changes AUTH-019
names for them: `fusion_viewer/character_check.py` (`_Prepared`, `_prepare`, `check_files`, `load_view`, the
checker's output, its module text, and one new origin-stage function); `fusion_viewer/viewmodel.py`
(`build_status`, `build_view`, and one new text constant); `fusion_viewer/build.py` (documentation text only);
and the new file `fusion_viewer/tests/test_promotion.py`.

Whether §39 reached `fusion_viewer/` at all is not decided here. AUTH-015 recorded "no existing code file is
modified, so none is needed" (`authorizations.md:4070`), and AUTH-016, AUTH-017 and AUTH-018 changed files in
this folder with no §39 text. This release is made to remove any doubt for AUTH-019, and it creates no
precedent for those entries.

Every other part of §39 remains held, including `fusion_synthesis/`, `fusion_engine/`, `proposer/`,
`server.py`, `dashboard.html`, `mythos_sync.py`, `modality_classifier.py`, `fusion_viewer/template.html`, the
successor-contract hold, and every other item on the §39 list. This release removes a prohibition and grants
nothing; authority to implement comes only from Act 2.

### Act 2 — Implementation (as issued)

**Operator decisions recorded (summarized, not quoted).** (1) Option 1: build the verified-origin mechanism.
(2) Verification is verbatim: the seven slots plus the ability's name and description. (3) Slice 1 shows the
origin in status text only; no template change. (4) Acceptance uses synthetic fixtures only; the operator's
first creative use will not be a parent crossed with its own descendant, which waits until shared ancestry is
handled. (5) Coda's property set (ability plus limitations) is the operator's own authoring, done after the
mechanism merges, and stays out of code and tests.

**Rules.**

- **R1 Field.** `fusion_origin` is optional and is read only in a character file. It is an object with exactly
  one key, `pair`, a non-empty string. `pair` is a pair slug (the pair file's stem, as the loader derives it),
  never a fusion name: the loader accepts two pairs with the same `fusion_name`, so a name is ambiguous.
  Any other shape is refused with a message that names the file.
- **R2 Strip.** `fusion_origin` is removed from the staged copy together with `ownership`. The source file is
  never modified. `fusion_synthesis/`, `schema.py` and the loader are unchanged; an unknown key anywhere else is
  still rejected.
- **R3 Timing.** Reading a file checks the field's shape only. Origin verification runs exactly once, as the
  last stage of `check_files`, against the library loaded with every file that passed, after the combined
  character load and the combined pair load. It never runs in the per-file character stage, the combined
  character stage or the per-pair stages. A profile that passes alone and whose origin pair is absent from, or
  mismatched in, the staged library fails at this stage. If a combined load failed, the stage is not run and
  each promoted profile is reported as not checked, with the reason.
- **R4 Verification.** Against the staged library, for each promoted profile: (O1) the named pair exists in
  the library; (O2) the profile's `name` equals that pair's `fusion_name` exactly; (O3) neither parent of that
  pair is itself a promoted profile, and the profile is not a parent of that pair; (O4) each of the seven
  slot descriptors equals the pair's descriptor for that slot, word for word; (O5) the profile has a property
  whose name and description equal the pair's emergent ability name and description, word for word. Each failure
  names the profile file and begins "origin:". The comparison reads authored data only; nothing is assembled.
- **R5 Viewer text.** For each promoted parent of a card, the following sentence is appended to
  `status.authored.text` (parent A first, then B), and nowhere else:
  `Parent "<name>" is recorded from the authored fusion pair <slug>. The profile's seven appearance slots and its ability's name and description match that card word for word; nothing else in the profile is compared with it.`
  The sentence must not say or imply that a profile inherits from, or is faithful to, its origin. Cards with no
  promoted parent, and every repository card, are byte-identical to before.
- **R6 Checker output.** A passing promoted profile prints one line of the same limited wording.
- **R7 Selectability.** A fusion becomes a selectable character only through a profile that passes R1 to R4.
  An unpromoted fusion stays a card only. The first-generation limit in O3 is a check, not part of the file
  format.
- **R8 Baselines.** The default build, and any `--characters-dir` build with no `fusion_origin` field, are
  byte-identical to the base.

**Limits and disclosures (part of this authorization).**

- **Verification is limited.** Matching the seven slots and the ability shows only that the profile records its
  origin card's slots and ability. It does not show complete inheritance fidelity. Not compared: limitations,
  activation, the interaction rule, concept, trait outcomes, exclusions, scene fields, slot lineage, or any
  other property. No code, test, message or page text may claim otherwise.
- **Grandparent denylist terms are not inherited.** A promoted profile's denylist is its own name, property
  names and `proper_nouns` as authored. Its origin parents' proper nouns are not added (the gap recorded in
  `CODA_PROVENANCE.md`). This slice does not fix, check or warn about it. A characterization test pins the
  current behaviour.
- **Shared ancestry is not handled.** The loader accepts a parent crossed with its own descendant. This slice
  neither blocks nor flags it.
- **Drift is partly caught.** Verification re-runs on every check and build, so an edit to the origin pair's
  slots or ability is caught. Edits elsewhere are not.

**Acceptance criteria.** All tests use synthetic fixtures built at run time in temporary folders, derived from a
repository pair as AUTH-018's tests are. No test reads a private file.

1. All existing tests pass unmodified (607 at base); no assertion is weakened or removed.
2. The default build is byte-identical: SHA-256 `0c44738a224c01cf50f21508579ec5fe2b15a9da83d03411f48f7e1e1c99aa98`.
3. With the operator's existing folder, read only, the `--characters-dir` build is byte-identical at the base and
   on the branch (the AUTH-018 record gives `615752e9c90592aac8d59a4a456929ce8d635f99c6dbecbd66058fc1ea44bbc6`).
4. A valid profile passes the checker; the build lists it as a character; the generation-2 pair resolves from
   either selection order.
5. An unpromoted fusion is absent from the character list and from the combinations.
6. The staged copy contains no `fusion_origin`; the source file's bytes are unchanged.
7. Each bad shape (not an object, extra key, non-string, empty) fails naming the file.
8. **Timing (c).** A profile that passes alone fails the origin stage when its origin pair is absent from the
   staged library, and fails separately for each of: name not equal to `fusion_name`; one slot descriptor
   differing; ability name differing; ability description differing. A spy test shows verification is called
   once, after the last combined load, with the complete staged library, and not during per-file validation.
9. A profile whose origin pair has a promoted parent, or which is a parent of its own origin pair, fails.
10. Two pairs sharing a `fusion_name`: the profile resolves only to the pair its slug names.
11. Two profiles that would be the same character fail through the existing collision mechanism.
12. The generation-2 card's status carries the R5 sentence; a test pins required phrases and the absence of
    "inherit", "faithful", "fidelity", "complete", "accurate" and "derived".
13. No generated HTML contains an absolute local path; no external card makes a golden-equivalence claim;
    repository cards keep their status byte for byte.
14. A profile that omits its origin parents' proper nouns still passes (characterization test for the disclosed
    gap).
15. Each of R1, R3, O1 to O5 and R5 is broken in turn and each break is caught by a test (mutation record in
    the PR).
16. No model, network or API call; IMP-001 is not reopened.

**Stop conditions.** Stop and ask if: any edit to `fusion_synthesis/`, `fusion_engine/`, `proposer/` or
`template.html` becomes necessary; the default-build hash changes; an existing test must be weakened; a test
would need a private file; a creative decision about Coda's content appears in code or a test; or the origin
comparison needs anything beyond the seven slots and the ability name and description.

### This authorization does NOT authorize

- Any edit to `fusion_synthesis/` (including `schema.py`, `loader.py`, the leak check and `data/`),
  `fusion_engine/`, `proposer/`, `server.py`, `dashboard.html`, `template.html`, golden snapshots, authored
  data or `.gitignore`; any schema change.
- Creating `coda_mashenclad.json`, a second-generation pair, or any private file; committing any private file
  or generated HTML; modifying the operator's source files.
- Automatic conversion of a fusion into a character; any invention or reinterpretation of abilities,
  limitations or visual traits.
- Fixing grandparent denylist inheritance; handling shared ancestry; later generations or fusion-to-fusion
  mechanisms.
- Any claim about synthesis quality or inheritance fidelity; any `ownership` inference.
- Any model, network or API call; any change to the IMP-001 M2 verdict or any governance ruling.
- Touching the two untracked scratch notes, or merging the pull request.

**Obligation.** "AUTH-019 SPENT AND CLOSED" is appended, append-only, in the next authorized PR that touches
`docs/authorizations.md`.

Per the register's standing rule, this entry authorizes only what it names. It does not amend, broaden or
reinterpret any other entry or document.

### Implementation and verification record (written before the merge; the PR carries the evidence)

- **Branch and commits.** `auth-019-fusion-promotion` from `2e0705c`: `1e29fbe` (the AUTH-018 closure and this
  entry, append-only, +201 -0), then `36c747c` (code and tests). Files changed: `docs/authorizations.md`,
  `fusion_viewer/character_check.py`, `fusion_viewer/viewmodel.py`, `fusion_viewer/build.py` (documentation text
  only) and the new `fusion_viewer/tests/test_promotion.py`. Not touched: `fusion_viewer/template.html`,
  `fusion_synthesis/`, `fusion_engine/`, `proposer/`, any existing test file, the two untracked scratch notes.
- **Tests.** Full discovery (`unittest discover -p "test_*.py"`) 638 tests OK (607 existing + 31 new); core
  `test_engine` 46 OK. Run on Python 3.12.10, the only runtime on the implementer's machine; the 3.10 and 3.11
  results are CI's and are in the PR. No existing test was edited. The real matrix is unchanged (SHA-256
  `3fa4d990...`).
- **Red before green.** The tests were written first. Against the unmodified code the first 30 of them reported 20
  failures and 7 errors (subtest failures counted singly); the single page-level test was added after they passed.
- **Mutation checks.** Twenty-two rules were each broken in turn, in a throwaway copy of the packages and never in
  the repository, each by an exact-match replacement that must apply exactly once, and each break was caught by a
  test: shape check removed; extra keys allowed; blank pair allowed; `fusion_origin` left in the staged copy;
  verification run twice; verification run despite a failed combined load; verification run on a library without
  the pairs; failed profiles kept in the passed list; a missing origin pair accepted; name need not equal the
  fusion name; a profile allowed to be a parent of its own origin pair; a promoted parent allowed; slots not
  compared; only the first slot compared; ability name not compared; ability description not compared; no
  sentence added; wording changed to "inherits"; sides reversed; the sentence put on the first-generation card;
  the checker's origin line never printed; the view gaining a key when nothing is promoted. A run aborted once
  because a later edit had changed the indentation one pattern matched; the runner refuses an edit that does not
  apply, so nothing was skipped silently. The pattern was corrected and all 22 were rerun on the final code.
- **Default build.** Byte-identical: SHA-256 `0c44738a224c01cf50f21508579ec5fe2b15a9da83d03411f48f7e1e1c99aa98`,
  170,033 bytes, built directly and asserted by a test.
- **Characters-dir build with no `fusion_origin`.** A build of the synthetic first-generation trio was taken at
  `2e0705c` before any change (202,723 bytes, SHA-256
  `446c3ff2d139cc353e3b8b263bbb59f1b87eea7184931b5efd2c06926f246200`, identical on two runs). A test pins it and
  it is identical on the branch.
- **Real folder, read only.** With the operator's `mashenclad` folder, the checker passed its two characters and
  its pair, and the build wrote 208,304 bytes, SHA-256
  `615752e9c90592aac8d59a4a456929ce8d635f99c6dbecbd66058fc1ea44bbc6`: identical to the AUTH-018 record. The four
  source files' SHA-256 prefixes (`b6be7816...` CODA_PROVENANCE.md, `1598f35b...` astra_mashenclad.json,
  `8f2d2f10...` red_mashenclad.json, `a0124df8...` red_mashenclad__astra_mashenclad.json) were identical before
  and after.
- **The page.** Run through the repository's node harness (the page's own script, a fake DOM): the sentence shows
  under "Status details", "Authored provenance", on exactly the two selection orders of the second-generation
  pair and on none of the other 70 pages rendered. It was not looked at in Chrome.
- **Behavior and limits to review.**
  - A profile that fails origin verification is dropped from the checker's passed list: no OK line is printed for
    it, and a build stops with exit 2 and writes nothing.
  - One profile can report several origin failures, one message per failed rule.
  - The origin stage does nothing when no file carries `fusion_origin`.
  - `fusion_origin` in a pair file is refused by the existing strict pair loader, not by new code (tested).
  - The named pair may be a repository pair (tested).
  - The stage-6 library load has no error handling: the files that passed have already loaded together in stages
    3 to 5. A defensive branch written first was removed as unreachable.
  - The disclosed limits stand, each pinned by a test or stated in the entry: grandparent denylist terms are not
    inherited; shared ancestry is not handled; only seven slots and the ability are compared.
- **What was not done.** No real Coda profile or second-generation pair was created; no private file is read by any
  test; nothing was written outside the repository except throwaway temporary folders and the session scratchpad.
  No model, network or API call. No Python 3.10 or 3.11 run locally; a scan of the changed files found no
  pre-3.12 f-string hazard, and CI is the confirmation.

AUTH-019 is exercised in a pull request and is not merged. Its closure record, and the PR merge, are separate acts
on the operator's approval.

### Correction to the verification record (added after review; the text above is not rewritten)

Recorded 2026-11-24 22:17:22 -0500 (machine clock). The operator's review of the pull request found two points, corrected here.

- **Which test covers which half of R3's "origin not checked" path.** The condition that blocks the origin stage
  has two independent halves: a failed combined load of the character files (`characters_conflict`) and a failed
  combined load of the pair files (`pairs_conflict`). The mutation entry above, "verification run despite a failed
  combined load", was caught by one test, and that test covers the character half only.
  - `test_when_a_combined_load_fails_the_origin_stage_is_not_run_and_says_so` forces the character files to clash.
    It covers `characters_conflict`. It does not cover `pairs_conflict`: reducing the condition to
    `characters_conflict` alone left every test passing, so the pair half had no coverage when the record above
    was written.
  - `test_when_a_combined_pair_load_fails_the_origin_stage_is_not_run_and_says_so`, added in `1218a5b`, forces
    only the pair files to clash while the character files load together. It covers `pairs_conflict`. It asserts
    that origin verification is not called, that the pair clash is reported and no character clash is, that the
    profile is reported as "origin not checked", that it is absent from the passed files, and that the checker exits
    2 and prints no OK line for it.
  - Each half was broken in turn in a throwaway copy and each test run against each break. With the condition
    reduced to `characters_conflict`, the character test passes and the pair test fails. With it reduced to
    `pairs_conflict`, the character test fails and the pair test passes. Unmutated, both pass. Neither test
    covers the other's half.
  - The suite is now 639 tests (607 existing + 32 new). The 22 mutation checks listed above were not re-run in full
    for this correction; only the two R3 halves were.
- **History of this entry's status line.** The entry was committed as NOT YET EXERCISED in `1e29fbe` and its status
  line was set to EXERCISED IN A PULL REQUEST, NOT MERGED in `af6cb58`. This history departs from the AUTH-016 to
  AUTH-018 precedent, in which each entry was committed already carrying that status; the final text matches.
- **Name match alone (added at the operator's request).** `test_a_profile_that_matches_a_fusion_in_every_checked_respect_but_declares_no_origin_is_an_ordinary_character`, added in `78cfa7d`, pins that a profile with a fusion's exact name, seven slots and ability name and description but no `fusion_origin` passes as an ordinary character, has origin None, stays selectable, and yields no "recorded from" sentence in either selection order; the suite is now 640 tests (607 existing + 33 new).

---

### AUTH-019 closure

**Status: AUTH-019 SPENT AND CLOSED.** Merged as `be5dc82` (PR #26, merge commit, 2026-11-25 03:31:30 UTC, per GitHub).
**Suite:** the implementer ran the full suite on `main` at `be5dc82`: 640 tests OK; the `main` CI run on `be5dc82` concluded `success` on Python 3.10, 3.11 and 3.12 (run 45540579341, per GitHub, read 2026-12-02).
**Recorded:** 2026-12-03 00:07:43 -0500 (machine clock).

AUTH-019 has been exercised in full and holds no remaining authority. This record authorizes nothing further. It supersedes the entry's earlier "NOT MERGED" status line without editing that line.

---

## AUTH-020

```
Authorizes:        An explicit, versioned output-contract selector in the IMP-001 proposer
                   validator, and one successor text contract ("imp-001-text-v2"). The successor
                   reads no-fusion candidate fields when their labels start lines, as well as in
                   the original semicolon form, and it widens only the separator syntax of
                   DECLARED LEVELS. The historical contract ("imp-001-m2") stays the default and
                   is unchanged in code and behavior. Also records the AUTH-019 closure above
                   and this entry.
Target scope:      proposer/m2_validate.py              (validate_output signature + dispatch;
                                                         new successor-only functions; constants)
                   proposer/tests/test_output_contract_v2.py  (new; synthetic fixtures only)
                   docs/authorizations.md               (AUTH-019 closure + this entry + the operator
                                                         statement + the implementation verification
                                                         record, all append-only)
                   proposer/m2_harness.py               (NOT changed; it keeps the default contract)
                   proposer/inputs/req_001_v1.0_sections_1-5.md (NOT changed)
Route:             operator issuance -> Stage 1, local: feature branch from `be5dc82`,
                   implementation, verification against the Stage 1 criteria, full diff and
                   verification record presented to the operator, no commit and no push ->
                   operator approval -> Stage 2, remote: commit, push the authorized branch,
                   pull request, CI verification on all three Python versions. The implementer
                   does NOT merge. The PR merge and any closure record are separate acts on the
                   operator's approval.
Granted by:        Kevin Brown, operator
Granted at:        2026-12-02 23:50 America/New_York (the machine-clock reading taken when the operator's
                   issuance message was processed, as that message instructs)
Basis:             The read-only output-contract audit of 2026-12-02 (Claude Code, handoff v2,
                   reported in chat; baseline `be5dc82`); the second reviews by Claude and
                   ChatGPT on 2026-12-02; the operator's decisions summarized below, including approval of amendments A-D
                   and of R3(d) as drafted; IMP-001 M2
                   Retrospective Lessons 001 (SHA-256 30c4c8a8…df0b), cited as research
                   evidence only
Status:            ISSUED — EXERCISED IN A PULL REQUEST, NOT MERGED
```

### Operator statement (verbatim)

> AUTH-020 — ISSUED as drafted in AUTH-020_Output_Contract_Reliability_Draft_v2.md.
>
> SHA-256:
> b8c5e3894d168f2fb6490c19c0888ad38f831e33f855bf5aacee4d93db210bc3
>
> I approve:
> - Amendments A–D.
> - Mixed-delimiter rule R3(d), in both directions.
> - All three disclosed implementation choices.
>
> Additional execution requirements:
> - Preserve, disclose and test the existing `---` divider behavior.
> - Create the local feature branch `auth-020-output-contract` before implementation. All Stage 1 changes must remain uncommitted on that branch. Main must remain untouched.
> - Preserve the Stage 2 commit order: authorization register, tests, implementation.
> - Report the PR URL, head SHA and CI results in chat after Stage 2. Preserve them for the eventual AUTH-020 closure record.
>
> Granted by: Kevin Brown, operator.
> Granted at: Record the current machine date and time in America/New_York.
>
> Verify the unsigned v2 document hash before completing the operator statement. Preserve the original unsigned document so its recorded hash remains independently verifiable.
>
> Proceed with Stage 1 implementation and local verification only.
>
> All authorized scope restrictions, acceptance criteria, evidence protections and stop conditions remain in force.
>
> Return the full diff and verification record for independent review.
>
> Do not commit, push, merge, initiate paid model calls or proceed to Stage 2 without my explicit approval.

**Issuance record.** The issuance adopts the unsigned draft `AUTH-020_Output_Contract_Reliability_Draft_v2.md`
(SHA-256 `b8c5e3894d168f2fb6490c19c0888ad38f831e33f855bf5aacee4d93db210bc3`, 28,538 bytes). The implementer
recomputed that hash from the file on disk before completing this entry, and it matched the hash in the operator
statement. The v1 draft (`AUTH-020_Output_Contract_Reliability_Draft.md`, SHA-256
`a381f2485ade221ef5fc695b1d7736f969b8fc2f4ccc6c2077f1c1ffcd185b06`) and the v2 file were not modified, so both
hashes stay independently verifiable. The entry below is the v2 register text, Part 2 of that draft, with these
edits only, which the operator did not list and which they may reject:
- the AUTH-019 closure placeholders (merge timestamp, suite count and CI result, machine clock) are filled with
  values read from GitHub and the machine;
- the entry's `Granted at` is filled with the machine-clock reading taken when the issuance message was
  processed, as the operator statement instructs;
- the entry's `Status` line reads "ISSUED — EXERCISED IN A PULL REQUEST, NOT MERGED", following the AUTH-019
  precedent in which the entry is committed already carrying the status its pull request gives it, in place of
  the draft's "ISSUED; NOT YET EXERCISED";
- this paragraph, the operator statement above and the verification record below are added.

**What this entry is.** It authorizes implementation work. It does not amend IMP-001 M2. M2's official verdict stays INVALID, and the experiment stays sealed with its one attempt consumed. Nothing done under this entry evaluates, replays or re-scores the M2 output.

**Operator decisions recorded (summarized, not quoted).**
1. Option B now: the validator accepts multiline candidates. Option C, a versioned structured JSON contract, is the long-term direction and is not authorized here.
2. Scope: the candidate-field grammar and the DECLARED LEVELS separator only. The limitation grammar stays unchanged and gets a characterization test.
3. Historical behavior is kept through an explicit contract selector. It is not kept by changing the existing grammar.
4. Fixtures are synthetic. The frozen M2 output is not copied into the repository.
5. Enforcing "no trailing text" is deferred to Option C.
6. Tighter semantic checks are deferred: a test-ID enumeration, a property-relevance check and near-duplicate detection.
7. A live structured-output provider probe is acceptable in principle under its own future authorization. None is authorized here.
8. Amendments A-D approved: A, structural separator removal from field boundaries; B, logical line
   boundaries preserved through extraction, with R4 distinguishing one line break from several;
   C, the network authorization wording below replaces every absolute network prohibition; D,
   acceptance split into Stage 1 (local) and Stage 2 (remote), with the operator statement and the
   implementation verification record inside the append-only register scope.
9. R3(d) accepted as drafted. Both directions of mixed formatting are permitted, and each has its
   own acceptance test.

**Rules.**

- **R1 Selector.** `validate_output` gains a keyword-only parameter `contract`, defaulting to `"imp-001-m2"`. The module defines exactly two contract identifiers, `"imp-001-m2"` and `"imp-001-text-v2"`, as named constants. Any other value raises `ValueError` before any check runs. No verdict is produced, and nothing falls back to either contract.
- **R2 Legacy unchanged.** Under `"imp-001-m2"`, every input gives a result identical to the base in verdict, check names, check order, details and parsed content. The existing objects `_CANDIDATE_BODY_RE`, `_LEVELS_RE`, `_LIMITATION_RE`, `_CANDIDATE_RE`, `_marker_lines`, `_sections`, `_proposal`, `_no_fusion` and `assess_reproducibility`, and the candidate joining step inside `_no_fusion`, keep their behavior. Any refactor that touches them must leave their results identical, and acceptance criterion 4 proves this. The legacy result dict gains no keys. `m2_harness.py` is not edited and keeps calling the default.
- **R3 Successor candidate grammar.** This rule applies only under `"imp-001-text-v2"`, to each candidate body after the existing joining step. That step joins a candidate's lines with LF and is unchanged. Line endings are normalized as today (CRLF and lone CR to LF) before parsing, and CRLF and LF are treated as equivalent.
  - **Line boundaries are preserved (Amendment B).** From the normalized body until every R3 check has finished, no step may replace, collapse or join line breaks into spaces. "Start of a line" means the start of the body or the position right after an LF in the body, and it is judged on the text as it stands, never on whitespace-collapsed text. A pattern class such as `\s` must not be used where it would let a line break stand in for a space or tab in a position test.
  - **(a) Detection.** Every occurrence of a recognized label in the body is found, case-insensitively. The labels are the same tokens the legacy grammar uses: `failed test(s):` (including `failed test:` and `failed tests:`) and `property ids:`. Each label must occur exactly once.
  - **(b) Legal position.** An occurrence is legal only if one of two things comes right before it, ignoring spaces and tabs (a line break is not ignored; it is what makes a line start):
    - the start of a line, optionally followed by one bullet (`-`, `*` or `•`) and its spaces; or
    - a `;`.

    Any other occurrence, including a label quoted inside the mechanism prose, makes the candidate malformed. This deliberately rejects some legitimate prose that quotes a label. That limitation is accepted for the interim text contract.
  - **(c) Order and content (Amendment A).** `failed test(s):` comes before `property ids:`. Field boundaries exclude the complete structural separator that belongs to the label that follows: any `;`, the spaces, tabs, line breaks and indentation before that label, and the optional bullet and its spaces, exactly as admitted by (b). Only the bullet that sits immediately before a label on that label's own line is part of the separator. A bullet character inside real content stays content.
    - Mechanism: the text before the first label, with the separator removed and an optional leading `Mechanism:` label stripped.
    - Failed tests: the text between the two labels, with the separator that belongs to `property ids:` removed.
    - Property ids: the text after the second label.

    All three must be non-empty. Structural separator tokens never satisfy a non-empty requirement: a field is empty if, after whitespace is removed, nothing remains or only `;` and bullet characters remain.
  - **(d) Mixed delimiters (operator ruling).** Each label's position is judged on its own, so one candidate may use `;` before one label and a line start before the other. Both directions are permitted: (i) the first label `;`-delimited and the second label line-start; (ii) the first label line-start and the second label `;`-delimited. Each direction has its own dedicated acceptance test (criterion 8). Every other label-position, uniqueness, ordering and non-empty requirement stays in force.
  - **(e) Unchanged checks.** Semicolons inside the mechanism are ordinary text. The checks that follow extraction are unchanged in meaning: real property ids, the candidate count and 1..n numbering, distinctness and the fewer-than-three explanation.
  - **(f) Diagnostics.** A malformed candidate fails a new successor-only check, `candidate_labels_well_formed`. Its detail names the candidate number and the specific fault: a duplicate label, a misplaced label, a missing label, a reversed order, or an empty mechanism, failed-tests or property-ids field (including a field that holds only structural separator tokens). That candidate is not evaluated further. `candidates_each_rejected` and `candidate_property_ids_valid` then fail for it with the detail "candidate n: labels malformed, not evaluated". Nothing is repaired, inferred or defaulted.
- **R4 Successor levels grammar.** Under `"imp-001-text-v2"`, the DECLARED LEVELS section text must match exactly, case-insensitively, `shared structure <n>`, then one separator, then `emergence <n>`. The section text is taken as the shared `_sections` returns it today (stripped, with lines beginning `---` already dropped; unchanged and shared with legacy), then after removing one optional trailing `.`. Its line breaks are LF and are preserved to the end of the check (Amendment B).
  - The separator is exactly one of: a single `;`, a single `,`, or a single line break (one LF). Only spaces or tabs may sit on either side of it. Whitespace of any other kind (form feed, vertical tab, no-break space and the like) is rejected.
  - A line holding only spaces or tabs between the two parts counts as a second line break.
  - Rejected: no separator, a doubled separator (including `;` or `,` followed by a line break), the reversed order, a duplicate declaration, more than one line break between the two, and any other text in the section.
  - Duplicate `DECLARED LEVELS` headings already fail `template_structure` in the shared `_sections`, before any levels check. That stays unchanged under both contracts. A test pins that neither copy is overwritten, merged or parsed.
  - The permitted values and their meaning are unchanged: shared structure 1–3, emergence 2 or 3.
  - This is stricter than the legacy grammar about surrounding prose. That is deliberate.
- **R5 Limitation grammar unchanged.** `limitations_sourced` behaves identically under both contracts. A characterization test pins the current behavior: one `limitation -> source` per line, a wrapped limitation does not match, and a line with no `->` contributes no entry.
- **R6 Result labelling.** A successor result carries `"contract": "imp-001-text-v2"`. Nothing in code, tests, messages or the PR may describe a successor VALID result as evidence of defensibility, creativity or correctness. The module docstring already says this, and the successor keeps it.

**Limits and disclosures (part of this authorization).**
- The successor fixes extraction only. Under both contracts, `failed test(s)` is still only checked for being non-empty. Property ids are still checked for existence, not for relevance. Distinctness is still exact text after normalization. Trailing text after a no-fusion report is still not detected.
- No live run uses the successor contract. Wiring it into a future experiment needs its own authorization.
- The fixtures reproduce the layout of the M2 output, not its words. No test reads, copies or evaluates any file under `C:\Users\User\WorldCraft-Evidence\`.
- The shared `_sections` drops any line beginning `---` before R4 sees the section text. The successor inherits this, because changing `_sections` would change legacy results. A `---` line between the two parts of the levels declaration is therefore judged as a single line break. A test pins this behavior and it is disclosed here.

**Network (Amendment C).** No proposer, model-provider, token-count or inference API calls are authorized. Network access is permitted solely for the GitHub operations explicitly required by this authorization:
- Read-only repository metadata verification.
- Branch publication and PR creation after explicit operator approval.
- CI status verification.

No other network activity is authorized. Merging remains prohibited.

**Stages (Amendment D).** Acceptance is divided into two stages.
- **Stage 1 — Local verification.** Complete the implementation, the regression suite, the legacy identity comparison, the mutation checks and the protected-file verification. Present the full diff and the verification record to the operator before pushing. Nothing is committed or pushed in Stage 1.
- **Stage 2 — Remote verification.** After explicit operator approval, commit the approved implementation and verification record, push the authorized branch, open the PR and verify CI on all three Python versions. Report the PR URL, head SHA and CI results. Stop without merging.

The operator statement and the implementation verification record are inside the authorized append-only scope of `docs/authorizations.md`. The record carries the Stage 1 local results. The PR URL, head SHA and CI results are reported to the operator and are not committed back to the branch, so the head SHA stays the approved one.

**Acceptance criteria.** Every test uses synthetic text built in the test file. The test file may use the existing dev cards through the existing `m2_support` helpers, which are read and never edited. No test reads a private file or evidence.

*Stage 1 — local (criteria 1-19).*

1. All existing tests pass unmodified: 640 at base. No existing test file is edited, and no assertion is weakened or removed.
2. Full discovery passes locally.
3. `validate_output` called with no `contract` argument behaves as `"imp-001-m2"`. An unknown identifier, an empty string and `None` each raise `ValueError`.
4. **Legacy identity.** For every no-fusion and proposal text used in the new tests, including every R3 and R4 variant, the legacy result at the base equals the legacy result on the branch, compared as the full result dict. The base results come from the base module, loaded from a throwaway copy of `be5dc82`, never from the working tree. The diff shows `_CANDIDATE_BODY_RE`, `_LEVELS_RE`, `_LIMITATION_RE`, `_CANDIDATE_RE`, `_marker_lines` and `_sections` unchanged.
5. **The intended fix.** A synthetic three-candidate no-fusion text in the M2 layout passes every candidate check under the successor and fails `candidates_each_rejected` and `candidate_property_ids_valid` under legacy. The layout: multiline mechanisms, semicolons inside the mechanism, a blank line, then `Failed test(s):` and `Property ids:` each starting a line.
6. The original single-line semicolon form passes under both contracts with the same parsed fields.
7. These variants pass under the successor: indentation, `-`, `*` and `•` bullets, label case changes, and CRLF and LF line endings.
8. **Mixed delimiters, one dedicated test per direction.** (a) First label `;`-delimited, second label line-start: passes, with the expected parsed fields. (b) First label line-start, second label `;`-delimited: passes, with the expected parsed fields. The two tests are separate and separately named.
9. Each of these is rejected under the successor with the specific `candidate_labels_well_formed` detail: a duplicate label (including a case-variant duplicate), a label inside the mechanism prose, a missing label, the reversed order, an empty mechanism, and whitespace-only failed-tests and property-ids fields.
10. **Structural separators never fill a field (Amendment A).** Negative tests, each rejected with the empty-field detail:
    - an empty mechanism immediately followed by the `failed test(s):` label with each supported bullet style (`-`, `*`, `•`), three cases;
    - an empty failed-tests field immediately followed by the `property ids:` label with each supported bullet style, three cases;
    - the same two fields empty with only a `;`, only indentation, or only a line break before the next label, and with CRLF in place of LF;
    - a property-ids field made only of `;`, bullet characters or whitespace.

    Positive controls: a field whose real content contains a bullet character, or ends in one on an earlier line, is accepted with its content intact.
11. **Line boundaries preserved (Amendment B), candidates.** (a) A label at a line start passes under both LF and CRLF. (b) The same text with the line break before that label replaced by a single space is rejected as a misplaced label, which shows that no step collapsed the break. (c) A line break inside the mechanism survives into the parsed mechanism text, with CRLF normalized to LF.
12. An attempt to inject a candidate boundary is rejected or isolated, not merged into a neighboring candidate: a `CANDIDATE n:` line placed inside another candidate's body, out of sequence.
13. Under the successor, an unknown property id is still rejected and bad numbering is still rejected.
14. The levels table under the successor:
    - `shared structure 3; emergence 2` accepted;
    - `shared structure 3, emergence 2` accepted;
    - `shared structure 3` then one line break then `emergence 2` accepted, under both LF and CRLF;
    - spaces or tabs on either side of a `;`, a `,` or the single line break accepted;
    - `shared structure 3 emergence 2` rejected;
    - `shared structure 3,, emergence 2` rejected;
    - `shared structure 3;` then a line break then `emergence 2` rejected;
    - `emergence 2; shared structure 3` rejected;
    - a duplicate declaration inside one section rejected;
    - two line breaks between the parts rejected, and a line of only spaces or tabs between the parts rejected;
    - a form feed or no-break space around the separator rejected;
    - duplicate `DECLARED LEVELS` headings: `template_structure` fails under both contracts and no levels are parsed from either copy;
    - a `---` line between the parts: the result is pinned, as disclosed above;
    - shared structure 4 and emergence 1 rejected.

    The legacy behavior on each row is pinned too.
15. The characterization test for R5 passes under both contracts with identical results.
16. **Determinism.** The same input validated twice gives an identical result dict.
17. **Mutation checks.** In a throwaway copy, never in the repository, each of these is broken in turn by an exact-match edit that must apply exactly once, and each break is caught by a test:
    - the unknown-contract `ValueError`;
    - the exactly-once label count;
    - the legal-position check;
    - the order check;
    - each of the three non-empty checks;
    - the separator removal in field boundaries, for the `;`, the line-break and indentation, and the bullet stripping, each broken separately (Amendment A);
    - the line-boundary preservation, by collapsing line breaks to spaces before the position check (Amendment B);
    - the R4 single-separator rule;
    - the R4 single-line-break rule;
    - the R4 other-whitespace rejection;
    - the R4 exact-match rule;
    - the legacy default.

    The record goes in the verification record.
18. `proposer/inputs/req_001_v1.0_sections_1-5.md`, `EXPECTED_PACKET_SHA256`, `SYSTEM_PROMPT` and `m2_harness.py` are byte-identical to the base, shown by diff. The implementation touches only the three target-scope files.
19. No new dependency. No proposer, model-provider, token-count or inference API call. In Stage 1 the only network activity is the read-only GitHub repository metadata lookups of Part 3 step 2. Any isolated Python check runs with `-I -B`.

*Stage 2 — remote (criteria 20-24).*

20. The operator's explicit approval of Stage 1 is on record before any commit or push. The content pushed is identical to the diff the operator approved, checked by a diff hash taken at approval and again before the push. Any difference stops the work.
21. The approved changes are committed in this order: the register entry, the tests, the implementation. Only the authorized branch `auth-020-output-contract` is pushed. A PR is opened and is not merged.
22. CI passes on the PR head on all three Python versions.
23. The PR description states that M2's verdict is unchanged and that no M2 artifact was read by any test.
24. The implementer reports the PR URL, the head SHA and the CI results, then stops without merging.

**Stop conditions.** Stop and ask if any of these happens:
- an edit outside the target scope becomes necessary;
- any legacy result changes;
- an existing test would need editing;
- the packet hash, REQ-001 text, system prompt or harness would change;
- a test would need an evidence or private file;
- the successor grammar cannot satisfy R3 without accepting an R3(b) violation;
- R3 or R4 cannot be satisfied without changing `_sections`, the candidate joining step or any other shared extraction code;
- any network activity beyond the GitHub operations listed under Network becomes necessary;
- a commit, push or PR would be needed before the operator approves Stage 1;
- the content to push differs from the diff the operator approved.

### This authorization does NOT authorize

- Any change to REQ-001, `SYSTEM_PROMPT`, the packet, `EXPECTED_PACKET_SHA256`, `m2_config.py`, `m2_request.py`, `m2_provider.py`, `m2_harness.py` or `m2_evidence.py`.
- Any read, copy, replay or evaluation of the M2 evidence. No replacement or diagnostic verdict for M2.
- Any proposer, model-provider, token-count or inference API call, dry run, live experiment or use of the consumed M2 attempt.
- Any network activity other than the GitHub operations listed under Network above.
- Any commit, push, branch publication or PR creation before the operator approves Stage 1.
- A structured-output (Option C) contract, schema or provider probe.
- Trailing-text enforcement. Any test-ID enumeration, property-relevance check or near-duplicate detection.
- Any change to `fusion_synthesis/`, `fusion_engine/`, `fusion_viewer/`, `server.py`, `dashboard.html` or any governance ruling.
- Any change to the shared extraction code (`_sections`, `_marker_lines`, `_CANDIDATE_RE`, the candidate joining step).
- Touching the two untracked scratch notes, or `.letta/`. Merging the pull request.

**Obligation.** "AUTH-020 SPENT AND CLOSED" is appended, append-only, in the next authorized PR that touches `docs/authorizations.md`.

Per the register's standing rule, this entry authorizes only what it names. It does not amend, broaden or reinterpret any other entry or document.

### Implementation and verification record (Stage 1, local; written before any commit)

Recorded 2026-12-03 00:07:43 -0500 (machine clock). This is the Stage 1 record. The PR URL, the head SHA and the CI results exist only
after Stage 2; they are reported to the operator in chat and are not committed back to the branch, so the head SHA
stays the approved one. The operator asked that they be preserved for the eventual AUTH-020 closure record.

- **Branch and state.** Local branch `auth-020-output-contract`, created from `be5dc82` before any implementation.
  `main` is untouched and still at `be5dc82`. At the time of this record nothing is committed, pushed or opened.
  Files changed in the working tree: `proposer/m2_validate.py` (+124 -15), the new
  `proposer/tests/test_output_contract_v2.py` (511 lines) and this register, append-only. Not touched:
  `proposer/m2_harness.py`, `proposer/inputs/req_001_v1.0_sections_1-5.md`, `proposer/m2_config.py`
  (`EXPECTED_PACKET_SHA256`), `proposer/m2_request.py` (`SYSTEM_PROMPT`), `proposer/m2_provider.py`,
  `proposer/m2_evidence.py`, `proposer/packet.py`, `fusion_synthesis/`, `fusion_engine/`, `fusion_viewer/`,
  `server.py`, `dashboard.html`, any existing test file, `.letta/`, the two untracked scratch notes, and
  `C:\Users\User\WorldCraft-Evidence\`.
- **Baseline.** `be5dc82` is the merge of PR #26, merged 2026-11-25 03:31:30 UTC. The full suite on `main` at
  `be5dc82` is 640 tests OK. The `main` CI run on that commit (run 45540579341) succeeded on Python 3.10, 3.11 and
  3.12.
- **Tests (criteria 1, 2).** Full discovery (`unittest discover -p "test_*.py"`) is 684 tests OK (640 existing + 44
  new) on Python 3.12.10, the only runtime on the implementer's machine; the 3.10 and 3.11 results are CI's
  and arrive in Stage 2. The core `test_engine` run is 46 OK. No existing test was edited. The new tests alone:
  44 OK. The full run was repeated on the final working tree, with this register already appended: 684 OK.
- **Red before green.** The tests were written first. Against the unmodified module the final test file reports
  44 of 44 tests in error (153 error events counting subtests singly): 152 `TypeError` for the missing `contract`
  keyword and 1 `AttributeError` for the missing constants. An earlier draft of the file had one test that passed on
  the unmodified module for the wrong reason (`TypeError` from the missing parameter); it was strengthened with a
  signature check before the code was written. The red run was taken again on the final file against a throwaway
  copy of `be5dc82`, which itself passes its 640 tests.
- **Legacy identity (criterion 4).** The base module was loaded from a throwaway copy of `be5dc82` made with
  `git archive` outside the repository (its `proposer/m2_validate.py` has SHA-256
  `2f32e1db121d7422e1a55eedf73b0be2e225522acf238412c24794114b262ac7`, equal to `git show be5dc82:` of that file), never
  from the working tree. Every text passed to `validate_output` while the new tests ran was recorded: 295 calls,
  186 distinct texts, covering every no-fusion and proposal text in the new tests and every R3 and R4 variant. For
  each, the base result was compared as the full result dict with the branch result called with no `contract`
  argument and with `contract="imp-001-m2"`: 372 comparisons, 0 mismatches. No legacy result gains a key. The diff
  leaves `_CANDIDATE_BODY_RE`, `_LEVELS_RE`, `_LIMITATION_RE`, `_CANDIDATE_RE`, `_marker_lines` and `_sections`
  textually unchanged; `_CANDIDATE_BODY_RE.match(body)` moved one indent level into the legacy branch of
  `_no_fusion`.
- **Mutation checks (criterion 17).** Nineteen mutations were applied in turn, in a throwaway copy of the working
  tree outside the repository, each by an exact-match edit that must apply exactly once (the runner refuses an
  edit that does not), and each was caught by a test: the unknown-contract `ValueError`; the exactly-once label
  count; the legal-position check; the order check; each of the three non-empty checks (three mutations); the
  separator removal, in four forms (a `;` not stripped; indentation and bullet not part of the separator; bullet
  characters counted as content; semicolons counted as content); the line-boundary preservation (line breaks
  collapsed to spaces before the position check); the R4 single-separator rule (separator optional, and
  separator repeatable); the R4 single-line-break rule; the R4 other-whitespace rejection; the R4 exact-match rule
  (`search` for `fullmatch`); the legacy default; and the line-break part of the separator removal. That last one
  needs two coordinated edits, each applying exactly once, because line breaks are removed twice (by the
  separator pattern and by `.strip()`), so breaking either alone changes nothing observable. The unmutated copy
  passed before the runs and the restored copy passed after them.
- **Protected files (criterion 18).** A diff against `be5dc82` of `proposer/inputs/`, `proposer/m2_harness.py`,
  `proposer/m2_config.py` (`EXPECTED_PACKET_SHA256` is `de29933e...`, unchanged), `proposer/m2_request.py`
  (`SYSTEM_PROMPT`), `proposer/m2_provider.py`, `proposer/m2_evidence.py`, `proposer/packet.py`, `fusion_synthesis/`,
  `fusion_engine/`, `fusion_viewer/`, `server.py`, `dashboard.html` and `docs/` (before this record was added)
  is empty.
- **File hashes at this record.** `proposer/m2_validate.py`: 21,743 bytes, SHA-256 `1f30c0ee1f4e6b9692688da5181630069efb8bc12036c9f187e7d8dbfd8c8d3d`.
  `proposer/tests/test_output_contract_v2.py`: 29,452 bytes, SHA-256 `bddc8f495486d4afad0cbdbbe74b0c955b5324fbee086a9f809ccc1fef739aac`. The hash of this register
  cannot be stated inside it; it is in the operator report.
- **No model, network or other API activity (criterion 19).** The only network activity was read-only GitHub
  repository metadata (PR #26's merge time, the CI run on `be5dc82`, `main`'s remote ref). Nothing was fetched into
  the repository or pushed. No test reads a private file or any M2 evidence; the fixtures reproduce the layout of
  the M2 output, not its words, and are built in the test file. Isolated Python checks ran with `-I -B`.
- **Implementation choices to review.**
  - The selector is `validate_output(..., *, contract="imp-001-m2")`. The original body became `_validate`, and
    `validate_output` is now the public wrapper that validates the identifier, dispatches, and adds
    `"contract": "imp-001-text-v2"` to a successor result, including its early-return results. `_proposal` and
    `_no_fusion` take an optional `contract` argument that defaults to the legacy contract. `__all__` also lists
    the three new constants.
  - Successor label tokens use `[ \t]` between words, not `\s`, so a label split across a line break is not a
    label. The same holds for the levels words: `shared structure <n>` and `emergence <n>` need spaces or tabs
    between the words and the number, which the legacy `\s*` does not require, and digits are ASCII `[0-9]`. A
    leading zero (`03`) therefore still reads as 3.
  - When a candidate has several faults the first is reported, in this order: a misplaced label (by position), a
    duplicate label, a missing label, reversed order, then an empty field. The fault strings are `misplaced
    label: <label>`, `duplicate label: <label>`, `missing label: <label>`, `labels in reversed order`, `empty
    mechanism`, `empty failed-tests field`, `empty property-ids field`.
  - The separator that belongs to a label is removed by the same position logic that admits the label. A run of
    `;` and whitespace before it is removed, and only the bullet on that label's own line. A bullet character
    inside real content stays content. A field is empty if only whitespace, `;` and bullet characters remain.
  - Under the successor the `declared_levels_present` check names the new grammar in its `detail`, so that one
    detail string differs between contracts. The R5 characterization tests normalize it and compare everything
    else, including `limitations_sourced` and the parsed limitation entries.
  - A candidate that fails `candidate_labels_well_formed` also fails `candidates_each_rejected` and
    `candidate_property_ids_valid` with "candidate n: labels malformed, not evaluated". The count, numbering,
    distinctness and fewer-than-three checks still run on the rest.
- **The `---` divider (disclosed and pinned).** The shared `_sections` drops any line beginning `---` before the
  levels grammar sees the section text. The successor inherits this, so `shared structure 3`, a `---` line, then
  `emergence 2` is judged as one line break and accepted; the legacy grammar rejects it. Three divider forms
  (`---`, `--- note`, an indented `---`) are pinned by a test, and a real blank line next to a divider is still
  rejected as a second break. `_sections` was not changed.
- **Limits that stand.** The successor fixes extraction only. `failed test(s)` is still only checked for being
  non-empty, property ids for existence, and distinctness is still exact text after normalization. Trailing text
  after a no-fusion report is still not detected. Prose that quotes a label mid-line is rejected, as R3(b)
  accepts. No live run uses the successor contract; wiring it into an experiment needs its own authorization.
- **An incident during Stage 1, disclosed.** While replacing literal bullet characters in the test file with
  escapes, the implementer's own one-off script opened the file for writing before encoding failed, and the file
  was left empty. It was rewritten whole from the session's copy with the same content plus the fixes already
  recorded here, and non-ASCII characters were built with `chr()`. The rewritten file was then re-verified: 44
  tests pass, the red run and the identity and mutation checks above were all taken on that final file. Nothing
  else was affected.
- **What was not done.** Nothing was committed, pushed, merged or opened. No model, token-count or inference call
  was made. No Python 3.10 or 3.11 run locally. Both changed Python files parse under the 3.10 grammar
  (`ast.parse(..., feature_version=(3, 10))`), and CI is the confirmation.

AUTH-020 is exercised in Stage 1 only, locally. The pull request, the CI results and the merge are separate acts that
follow the operator's explicit approval; the merge and the closure record are the operator's.

---

### AUTH-020 closure

**Status: AUTH-020 SPENT AND CLOSED.** Merged as `9d97dbe` (PR #27, merge commit, 2026-12-03 05:29:51 UTC, per GitHub).
**PR:** head `e207cf626720ae5384d21ea0b804ca5de9fbce94`; PR CI run 47041534557 concluded `success` on Python 3.10, 3.11 and 3.12 (per GitHub, read 2026-12-05).
**Suite:** the implementer ran the full suite on `main` at `9d97dbe`: 684 tests OK; the `main` CI run on `9d97dbe` concluded `success` on Python 3.10, 3.11 and 3.12 (run 47042998875, per GitHub, read 2026-12-05).
**Recorded:** 2026-12-05 23:05:06 -0500 (machine clock).

AUTH-020 has been exercised in full and holds no remaining authority. This record authorizes nothing further. It supersedes the entry's earlier "NOT MERGED" status line without editing that line.

---

## AUTH-021

```
Authorizes:        Milestone-aware integration of the IMP-001 proposer harness. Adds an explicit
                   milestone identity (label, evidence-file prefix, record-type prefix, output
                   contract) to the harness configuration, and one new committed configuration
                   for IMP-001 M3: its own evidence root, the pair Pell Dunmore x Tamsin Vey, a
                   pinned packet hash, and the successor contract "imp-001-text-v2". The new
                   configuration ships with an execution lock, so it cannot make any provider
                   call. Adds explicit CLI selection among committed configurations only. M2's
                   configuration, behavior, record formats and reservation protection are
                   unchanged. Also records the AUTH-020 closure and this entry.
Target scope:      proposer/m2_config.py      (milestone identity fields with M2-preserving defaults;
                                               COMMITTED_M3_CONFIG; execution lock; docstring)
                   proposer/m2_harness.py     (milestone-driven file names and record types;
                                               contract pass-through; lock, contract and isolation
                                               guards; CLI selection among committed configs only)
                   proposer/m2_evidence.py    (milestone-driven reservation/artifact prefixes and
                                               milestone label; foreign-artifact guard)
                   proposer/tests/test_m3_milestone.py  (new; synthetic data, temporary roots,
                                               mocked provider only)
                   docs/authorizations.md     (AUTH-020 closure + this entry + the operator statement
                                               + the implementation verification record, all append-only)
Route:             operator issuance -> Stage 1, local: bounded read-only inspection, then a
                   feature branch from `9d97dbe`, implementation, verification against the
                   acceptance criteria, full diff and verification record presented to the
                   operator, no commit and no push -> operator approval -> Stage 2, remote:
                   commit, push the authorized branch, pull request, CI verification on all three
                   Python versions. The implementer does NOT merge. The merge and the AUTH-021
                   closure record are separate acts on the operator's approval.
Granted by:        Kevin Brown, operator
Granted at:        2026-12-05 22:39 America/New_York (the machine-clock reading taken when the operator's
                   issuance message was processed, as that message instructs)
Basis:             The M3 direction agreed 2026-12-04 between the operator, Claude and ChatGPT
                   (ChatGPT's "M3 Direction: Response to Claude" and Claude's reply, reported in
                   chat); the read-only repository check at `9d97dbe` recorded in the draft; the
                   operator's eight integration requirements of 2026-12-04; the pair finding of
                   2026-12-05 (all six development pairs keyed; existence disclosed, content not)
                   and ChatGPT's "M3 Pair Selection Review" of the same date; the operator's
                   decisions of 2026-12-05 (pair confirmed, lock accepted, R3 and R7 as drafted,
                   Claude as blind primary reviewer and ChatGPT as secondary after its key
                   exposure); the P1 record; IMP-001 M2 Retrospective Lessons 001 (SHA-256
                   30c4c8a8…f0b), cited as research evidence only
Status:            ISSUED — EXERCISED IN A PULL REQUEST, NOT MERGED
```

### Operator statement (verbatim)

> AUTH-021 — ISSUED as drafted in AUTH-021_M3.1_Milestone_Harness_Draft_v3.md, with the P1 factual clarification below.
>
> Approved unsigned document SHA-256:
> 23abc6fce045cffb5799079743c690e2c36597899220d0eed15d5659075aaefd
>
> Document size: 30,741 bytes.
>
> **Operator statement — P1(a)–(e)**
>
> (a) I confirm Pell Dunmore × Tamsin Vey as the M3 experimental pair.
>
> (b) I confirm that the private DEV-CHAR-001 evaluation key contains pairing sections for all six development pairs. M3 is a partially blinded experiment.
>
> (c) I confirm the following exposure record:
>
> - I know the authored solution.
> - ChatGPT was accidentally exposed to the evaluation key through an upload to this ChatGPT Project and will serve as the secondary, non-blind reviewer.
> - To the best of my knowledge, Claude AI, Claude Code and the proposer have not been exposed to the evaluation key.
> - Claude AI will conduct the blind primary review.
>
> This clarification supersedes the conflicting wording in P1(c) concerning uploads to this Project.
>
> (d) I confirm the reference evaluation-key SHA-256:
>
> 810F9892A976F76DB3B2F1F2A9FB4F9D34ADB32ADC50E081A574E3731EA81DB9
>
> The Desktop reference copy remains under my custody and must not be edited, re-saved or re-exported.
>
> (e) I approve the custody, review order, verdict-freezing and reveal restrictions. The Pell × Tamsin section will be revealed to Claude AI only after both required review records are frozen and hashed.
>
> **Implementation approval**
>
> I accept R1–R8, all 17 acceptance criteria, the five-file target scope, the execution lock, all exclusions and stop conditions.
>
> Granted by: Kevin Brown, operator.
>
> Granted at: Record the current machine date and time in America/New_York.
>
> Verify the unsigned v3 document hash and preserve the original unsigned file unchanged.
>
> Proceed with AUTH-021 Stage 1 only, following Part 4 of the approved draft.
>
> Use controlled timestamps and other nondeterministic inputs for the M2 identity comparison so that byte-for-byte comparisons are meaningful. Use mocked credentials and connections for testing only.
>
> Record the AUTH-020 closure within the authorized register append.
>
> Return the full diff, verification record, pinned M3 packet hash and changed-file hashes for independent review.
>
> Do not commit, push, merge, access protected evidence, inspect the evaluation key, create the real M3 evidence directory, lift the committed execution lock or make any provider calls.
>
> Stage 2 requires my separate explicit approval.

**What this entry is.** It authorizes offline implementation work only. It does not issue or authorize IMP-001 M3 execution. That is M3.2, which needs its own protocol and authorization. It does not amend IMP-001 M2. M2's official verdict stays INVALID, its evidence stays sealed, and its single attempt stays consumed. Nothing done under this entry reads, replays, re-scores or re-evaluates the M2 output.

**Rules.**

- **R1 Milestone identity.**
  - The harness configuration gains an explicit milestone identity with four parts: milestone label, evidence-file prefix, record-type prefix and output-contract identifier. The defaults reproduce M2 exactly: `"IMP-001 M2"`, `"M2_"`, `"imp-001-m2"` and `"imp-001-m2"`.
  - The implementer chooses the representation (added `M2Config` fields with defaults, or a small frozen identity object) after the inspection and discloses it.
  - No module is renamed. Every existing module-level constant that existing tests import (`RESERVATION_NAME`, `ARTIFACT_PREFIX`, `NON_ATTEMPT_PREFIX`, `RUN_RECORD`, `BILLING_ADDENDUM` and any others the inspection finds) stays exported with its current M2 value.

- **R2 M2 unchanged.** Under the M2 identity:
  - every existing `COMMITTED_CONFIG` field keeps its value;
  - for the same mocked inputs, every evidence file name, `record_type`, key set, key order and value matches the base `9d97dbe` exactly, across dry-run reports, reservation, attempt logs, run record, billing addendum, verdict and review files;
  - M2 records gain no keys, including no `milestone` or `contract` keys;
  - guard order, retry behavior, spend guard, reservation semantics and CLI behavior (`python -m proposer.m2_harness dry-run | run --authorization-ref X`, including the no-key message) are unchanged;
  - `EXPECTED_PACKET_SHA256` is untouched.

- **R3 M3 committed configuration.** `COMMITTED_M3_CONFIG` is defined in `proposer/m2_config.py`, which stays the single reviewed location for experimental configuration and evidence roots (A3). It sets:
  - milestone `"IMP-001 M3"`, file prefix `"M3_"`, record-type prefix `"imp-001-m3"`, contract `"imp-001-text-v2"`;
  - evidence root `C:\Users\User\WorldCraft-Evidence\imp-001-m3`. This is a configuration value only; the directory is not created;
  - pair `("pell_dunmore", "tamsin_vey")`;
  - `expected_packet_sha256`: the hash the unmodified `proposer/packet.py` produces for this pair at the baseline, computed offline, pinned and recorded in the verification record;
  - model, `max_tokens`, thinking type, spend cap, prepaid backstop and rates equal to M2's committed values. These are placeholders that M3.2 must re-confirm. Pricing must be re-verified in M3.2 before the lock is lifted.

- **R4 Execution lock.**
  - `COMMITTED_M3_CONFIG` carries an execution lock, set.
  - When the lock is set, `dry_run` and `run` raise `HarnessStop` as their **first** action: before the API-key check, evidence-root verification, packet build, any network connection, any token count and any evidence write. Through the CLI this exits 2 with a message naming the lock.
  - The lock defaults to off, so M2 behavior is unchanged under R2.
  - No flag, environment variable or argument can lift it. Lifting it requires a reviewed code change under a separate M3.2 authorization.

- **R5 Milestone isolation.**
  - Each milestone's evidence store recognizes and counts only artifacts with its own prefix.
  - The harness refuses to run when the selected configuration's evidence root equals, contains or is contained in another committed configuration's evidence root.
  - That comparison must give the same answer on Windows and on the Linux CI runner. The committed roots are Windows paths, which `os.path` on Linux treats as relative, so committed roots are compared as Windows paths, case-insensitively (for example with `pathlib.PureWindowsPath`), not with platform `os.path` alone.
  - An M3 store refuses to operate in a root that holds another milestone's attempt artifacts.
  - An existing reservation blocks only its own milestone.

- **R6 Contract dispatch and identity recording.**
  - The harness passes the configured contract to `validate_output`.
  - The contract is checked against `m2_validate.CONTRACTS` at the start of `dry_run` and `run`, before any network activity or evidence write. An unknown contract never reaches the point after spending.
  - Under M3, the reservation, run record, verdict and dry-run report record the milestone label and contract identifier. Under M2, nothing is added (R2).

- **R7 Configuration selection.**
  - The CLI gains one option, `--milestone {m2,m3}`, which selects among the committed configurations by name. The default is `m2`, so existing invocations behave as before.
  - `--milestone m3` reaches `COMMITTED_M3_CONFIG` and stops on the lock (R4).
  - No option, environment variable or argument can set or override the evidence root, pair, packet hash, contract, model, token ceiling, spend cap, rates or lock (A3). The existing rejection of `--root` and `--evidence-root` stays.
  - Library callers keep passing `cfg` as they do today.

- **R8 Mechanical labels only.** A VALID result under any contract means mechanical validity only. Nothing in code, tests, messages or the PR describes it as defensibility, emergence, creativity or correctness.

**Limits and disclosures (part of this authorization).**

- After this entry merges, M3 still cannot execute. Three things stop it independently: the lock (R4), the evidence root not existing, and the absence of an M3.2 authorization.
- The pinned M3 packet hash fixes the generation input. Any later change to the pair, packet, REQ-001 text or system prompt invalidates the pin and needs reviewed approval.
- The successor contract's known limits, recorded in AUTH-020, carry over unchanged. `failed test(s)` is only checked for being non-empty. Property ids are checked for existence, not relevance. Distinctness is exact text after normalization. Trailing text is not detected.
- **Carried forward to the M3.2 protocol.** These are recorded here so they are not lost. This entry does not adopt them.
  - **Research question.** Can WorldCraft independently generate a defensible, genuinely emergent fusion without access to an existing authored solution, and how does its result compare with that solution after independent evaluation? Matching the authored design is not scored as better than producing a different defensible fusion.
  - **Outcome classes:**
    - defensible and resembling the design (independent convergence);
    - defensible and different (independent exploration);
    - mechanically valid but creatively unsuccessful;
    - mechanically valid, justified no-fusion;
    - mechanically invalid.
  - **Review order.**
    1. Claude performs the **blind primary review** first. It is recorded, signed, dated and SHA-256 hashed.
    2. ChatGPT then performs the **secondary review** without seeing Claude's record. It is labeled as made by a reviewer exposed to the authored solution, and it is recorded and hashed.
    3. Only then does the operator reveal the key's Pell × Tamsin section to Claude, for a separate final comparison record. That comparison changes no earlier verdict.
    4. Where the two reviews disagree, the blind primary review is the record of the experiment's independent judgment. The secondary review's disagreement is preserved, not resolved by averaging.
  - **Keeping Claude blind until the reveal.** Claude does not search past conversations or Project documents for DEV-CHAR-001 key content. The operator does not upload the `m2-review-pack` or the key to any Claude chat or to this Project.
  - **Operator's role.** The operator authorizes and holds custody. He does not steer the prompt, influence the initial reviews or choose among attempts (there is one attempt).
  - **Invented Bridge.** If the Invented Bridge / Test 4 question becomes relevant, the affected semantic judgment stays unresolved until an explicit ruling is recorded. That ruling may not use the evaluation key as its basis.

**Network.** No proposer, model-provider, token-count or inference API calls. Network access is permitted only for these GitHub operations:
- `git fetch` and read-only repository metadata to establish the baseline and verify the AUTH-020 closure values;
- branch publication and PR creation, after explicit operator approval of Stage 1;
- CI status verification.

**Stages.**
- **Stage 1, local:** bounded read-only inspection, implementation, full regression suite, M2 identity comparison, mutation checks and protected-file verification. The full diff and the verification record go to the operator. Nothing is committed or pushed.
- **Stage 2, remote:** after explicit operator approval, commit the approved diff and verification record, push the authorized branch, open the PR and verify CI on Python 3.10, 3.11 and 3.12. Report the PR URL, head SHA and CI results, then stop without merging. The PR URL, head SHA and CI results are reported to the operator, not committed back.

**Acceptance criteria.**

Test data rules:
- Tests use synthetic data, temporary evidence roots and the existing mock-connection approach.
- They may read the dev cards in `dev_data/prop001/characters/` and use the `m2_support` helpers. The helpers are read, never edited.
- No test touches `C:\Users\User\WorldCraft-Evidence\` or any private file.

1. The full discovery suite (`python -m unittest discover -p "test_*.py"`) passes. The baseline count is re-established at `9d97dbe`, and every existing test passes unedited.
2. `test_engine` passes.
3. **M2 identity (R2).** The same mocked scenarios run through the base module set (loaded from a throwaway copy of `9d97dbe`) and through the new module set. Every written file and returned dict is compared byte for byte, with zero differences. Scenarios:
   - dry-run complete; dry-run count stop;
   - spend-guard stop;
   - complete VALID proposal; complete VALID no-fusion; complete INVALID;
   - refusal; truncation;
   - transport failure before send; ambiguous transmission;
   - milestone already reserved;
   - CLI with no key.
4. `COMMITTED_CONFIG` existing field values equal the base, field for field. Every R1-listed module constant keeps its base value.
5. **M3 values (R3).** `COMMITTED_M3_CONFIG` has the stated values. Its packet hash equals the value recomputed by `proposer/packet.py` for Pell × Tamsin.
6. **Lock (R4).** With the M3 config as committed, `dry_run` and `run` each raise `HarnessStop`, both with and without an API key present. The mock connection factory records zero connection attempts, and zero files are written to the temporary root.
7. **Contract dispatch (R6).** Lift the lock *in test only*, via `dataclasses.replace` on a temporary-root copy. A mocked complete run on M3 is then validated under `imp-001-text-v2`. To prove it, use a synthetic multiline-field output that is VALID under v2 and INVALID under legacy. The reservation, run record, verdict and dry-run report carry `"IMP-001 M3"` and `"imp-001-text-v2"`. Every file is `M3_`-prefixed and every record type is `imp-001-m3-*`.
8. **Malformed successor output.** Under the M3 test configuration, malformed synthetic output yields INVALID with failed checks recorded. Cover at least: a missing section, a bad levels line, an unknown property id, and a truncated stop reason. No review files are written in those cases.
9. **Unknown contract.** A configuration naming an unknown contract stops at the start of `dry_run` and `run`, with zero connection attempts and zero files written.
10. **Isolation in both directions (R5)**, with temporary roots:
    - an M2 reservation in root A does not block M3 in root B;
    - an M3 reservation in root B does not block M2 in root A;
    - overlapping or equal roots are refused;
    - an M3 store in a root holding `M2_` attempt artifacts is refused.
11. **Selection (R7).**
    - The default CLI path resolves to `COMMITTED_CONFIG`.
    - `--milestone m3` resolves to `COMMITTED_M3_CONFIG` and exits 2 on the lock.
    - An unknown `--milestone` value is rejected by the parser.
    - No CLI option or environment variable changes the root, pair, packet hash, contract, model, tokens, cap, rates or lock.
12. **Mutation checks.** Each of these mutations, applied in a throwaway copy, is caught by at least one test:
    - drop the contract pass-through;
    - hardcode the legacy contract;
    - disable the lock;
    - move the lock check after the API-key check;
    - move the lock check after the token count;
    - collapse the M3 prefix to `M2_`;
    - add a `contract` key to M2 records;
    - remove the root-overlap guard;
    - make the overlap guard use platform `os.path` only;
    - remove the foreign-artifact guard;
    - accept an unknown contract;
    - change an M2 record type;
    - let a CLI option override the evidence root;
    - change the `--milestone` default.
13. **Protected files.** The diff against `9d97dbe` changes only target-scope files. These are explicitly unchanged:
    - `proposer/m2_validate.py`, `m2_request.py`, `m2_provider.py`, `packet.py`;
    - `proposer/inputs/`, `dev_data/`, `docs/imp_001_m2_measurement_protocol.md`;
    - every existing test file and `m2_support.py`;
    - `fusion_synthesis/`, `fusion_engine/`, `fusion_viewer/`, `server.py`, `dashboard.html`.
14. **No network or provider activity** beyond the listed GitHub operations, stated in the verification record.
15. CI succeeds on Python 3.10, 3.11 and 3.12 (Stage 2).
16. **Cross-platform root comparison.** The R5 overlap tests pass on the Linux CI runner using the committed Windows-path roots and synthetic Windows-path variants (case differences, trailing separators, a nested subfolder).
17. The existing forbidden-token scan in `test_m2_evidence.py` still passes. No new file-deletion or rename calls are introduced in the scanned modules.

**Stop conditions.** Stop and report if any of these happens:
- the inspection shows a change is needed outside the target scope;
- any M2 output, record, constant or behavior would differ from the base;
- an existing test would need editing;
- the M3 packet hash cannot be pinned from the unmodified `packet.py`;
- the packet, REQ-001 text, system prompt or `m2_validate.py` would change;
- a test would need an evidence or private file, or the evaluation key;
- the lock cannot be placed ahead of every other action in `dry_run` and `run`;
- the overlap comparison cannot be made platform-independent within the target scope;
- any provider or token-count call becomes necessary;
- any network activity beyond the listed GitHub operations;
- a commit, push or PR would be needed before operator approval of Stage 1;
- the content to push differs from the approved diff.

### This authorization does NOT authorize

- Lifting the M3 execution lock, or any M3 dry run, token count, paid attempt or other provider call.
- Creating `C:\Users\User\WorldCraft-Evidence\imp-001-m3` or any other evidence directory.
- Drafting or committing the M3.2 protocol, the review procedure or the Invented Bridge / Test 4 clause.
- Re-verifying or changing rates, model, token ceiling or spend cap for M3.
- Opening, reading, quoting, summarizing or searching for the DEV-CHAR-001 evaluation key, or generating, suggesting or recording any fusion mechanism for any pair.
- Any read, copy, replay or evaluation of M2 evidence. Any replacement or diagnostic M2 verdict.
- Any change to `m2_validate.py`, the contracts, `m2_request.py`, `m2_provider.py`, `packet.py`, REQ-001, `SYSTEM_PROMPT`, `EXPECTED_PACKET_SHA256`, dev data or existing tests.
- Structured output (Option C), the Invented Bridge spec clarification, or any governance ruling.
- Touching the untracked scratch notes or `.letta/`.
- Merging the pull request.

**Obligations.**
- This PR appends the AUTH-020 closure (Part 3).
- "AUTH-021 SPENT AND CLOSED" is appended, append-only, in the next authorized PR that touches `docs/authorizations.md`.

Per the register's standing rule, this entry authorizes only what it names. It does not amend, broaden or reinterpret any other entry or document.

### Implementation and verification record (Stage 1, local; written before any commit)

Recorded 2026-12-05 23:05:06 -0500 (machine clock). This is the Stage 1 record, as corrected after the operator's conditional acceptance
(see "Operator-approved Stage 1 amendments" below). The PR URL, the head SHA and the CI results exist only after Stage 2; they
are reported to the operator in chat and are not committed back to the branch, so the head SHA stays the approved one.

- **Unsigned draft.** The approved v3 draft was verified before work began: `AUTH-021_M3.1_Milestone_Harness_Draft_v3.md`,
  30,741 bytes, SHA-256 `23abc6fce045cffb5799079743c690e2c36597899220d0eed15d5659075aaefd`, equal to the operator's value. It
  was read, not modified, and still sits unchanged in the Downloads folder. The entry text above is that draft's Part 2, copied
  with the operator statement, the issuance time and (by the operator's amendment 3) the status line filled in.
- **Branch and state.** Local branch `auth-021-m3-milestone`, created from `9d97dbe` before any implementation. `main` is
  untouched and still at `9d97dbe`. At the time of this record nothing is committed, pushed or opened. Files changed in the
  working tree, which are exactly the five files of the target scope: `proposer/m2_config.py` (+74 -4),
  `proposer/m2_evidence.py` (+46 -9), `proposer/m2_harness.py` (+91 -38), the new `proposer/tests/test_m3_milestone.py`
  (525 lines) and this register, append-only. No file outside the target scope was touched. No existing test was edited.
- **Baseline.** `git fetch origin` was run; `origin/main`, local `main` and `HEAD` were all `9d97dbeda15c23f8e8c72f76d38fda7b43761957`
  and the tracked tree was clean (the two untracked scratch notes were left alone). The register had no AUTH-021 entry. The
  full suite on `main` at `9d97dbe` is 684 tests OK (Python 3.12.10, the only runtime on the implementer's machine).

#### Operator-approved Stage 1 amendments

The operator accepted Stage 1 conditionally and approved three amendments within the existing AUTH-021 authorization and its
five-file target scope. Each is recorded here, together with the mechanism by which it was verified.

1. **Foreign-artifact guard restricted to non-M2 configurations.** The first Stage 1 version applied the guard to every store,
   so an M2 store refused a root holding `M3_` attempt artifacts. That was a change to historical M2 behavior that R5 does not
   authorize. `EvidenceStore.foreign_artifacts()` now returns an empty list for the M2 store (prefix `M2_`), so M2's
   `assert_milestone_open()`, `reserve()` and `dry_run()` behave as they did at `9d97dbe` in every root. M3 still rejects attempt
   artifacts of any other milestone, and the root-overlap guard is unchanged by this amendment. Verified by: two new M2
   regression tests (store level and a full run in a root holding `M3_` files); a new test that M3 rejects `M2_` and `M4_`
   artifacts of every attempt kind; three new identity scenarios with `M3_` files present (below); and mutation 15 (below).
2. **Parent-directory components (`..`) in the root-overlap guard.** `PureWindowsPath` does not resolve `..`, so
   `<M3 root>\..\imp-001-m2` is the M2 root once resolved but compared as a path under the M3 root. **Selected approach: compare
   each root both as written and with `..` lexically resolved by `ntpath.normpath`, and treat a pair as overlapping if any
   combination overlaps.** It is fail-closed, since it can only refuse more than the as-written comparison, and it is
   platform-independent, since both `PureWindowsPath` and `ntpath` are pure string functions that do not consult the host's
   `os.path`. Lexical resolution is the reading that `verify_root` later applies (it requires `realpath` to equal `abspath`, which
   resolves `..` lexically), so a root that passes verification is the root the guard compared. Rejecting every `..` was the
   alternative; it was not chosen because it would refuse harmless M2 roots that the baseline accepts. Committed root values were
   not changed. Verified by: new tests for `..` through `roots_overlap` and through `dry_run` and `run` (case, nesting, forward
   slashes, a trailing separator, climbing above both roots, and genuinely separate roots that contain `..`); a test that
   re-runs the comparison with `os.path` replaced by `posixpath` and gets the same answers (simulating the Linux runner); a source
   test that none of the comparison functions mention `os.path`; and mutation 16 (below).
3. **Status line.** The entry's Status is `ISSUED — EXERCISED IN A PULL REQUEST, NOT MERGED`, following the AUTH-020 precedent. The
   v3 draft carried `ISSUED — NOT YET EXERCISED   [on signature]`. This is an operator-approved adjustment to this entry's own
   appended text. It does not authorize opening the pull request during Stage 1, and none has been opened.

The operator also accepted these Stage 1 disclosures as reported: `--milestone` is a per-subcommand option; the first red run was weak
because it stopped at an import error; Linux confirmation of acceptance criterion 16 is deferred to Stage 2 CI; and the milestone
identity representation and the committed M3 configuration stand as implemented.

- **Supported invocation syntax.** `--milestone {m2,m3}` is an option of each subcommand, written after the subcommand name:
  `python -m proposer.m2_harness dry-run --milestone m3` and `python -m proposer.m2_harness run --authorization-ref X --milestone m3`.
  The default is `m2`. `--milestone m3 dry-run` (before the subcommand) is rejected by the parser. The syntax is in the module docstring
  and pinned by a test.

#### Verification (repeated on the final working tree)

- **Tests (criteria 1, 2).** Full discovery (`unittest discover -p "test_*.py"`) is **732 tests OK** (684 existing + 48 new) on Python
  3.12.10. The core `test_engine` run is **46 OK**. The new tests alone: 48 OK. No existing test was edited. The 3.10 and 3.11 results
  are CI's and arrive in Stage 2. The full run was repeated with this register already appended.
- **Red before green.** The test file was first written before any implementation and failed at import (`ImportError: cannot import
  name 'COMMITTED_CONFIGS'`), which is one error that stops every test in the file. That run shows only that the new names did not exist.
  The evidence that the tests can fail is the mutation set below.
- **M2 identity (criterion 3, including the new scenarios).** The base module set came from a throwaway `git archive 9d97dbe` copy
  outside the repository, never from the working tree. Both module sets ran the same mocked scenarios with a counter clock, a counter
  `uuid4`, fake git information, no sleeping and scripted fake connections, and every file written and every value returned or raised was
  compared byte for byte: **18 scenarios, 184 files compared, 0 differences**. The original 15 are: dry-run complete; dry-run count stop;
  spend-guard stop; valid proposal; valid no-fusion; invalid; refusal stop reason; truncation (`max_tokens`); transport failure before send
  (three connect failures); ambiguous transmission; milestone already reserved (second run refused); HTTP 529; dry run after a reservation;
  CLI with no key (both commands); CLI argparse rejections. The three new ones seed the evidence root with `M3_RESERVATION.json`,
  `M3_RUN_RECORD.json`, `M3_ATTEMPT_1_START.json` and an `M3_DRYRUN_` report first: an M2 dry run; an M2 complete run; and an M2 run followed
  by a second run that is refused. The comparison scripts are in the session scratchpad and are not committed.
- **Identity negative controls.** Control 1, a copy altered to add a `contract` key to M2 records: **52 differences**. Control 2, a copy
  with the symmetric foreign-artifact guard restored: **3 differing scenarios** (the three `M3_`-files scenarios; the other 15 stay
  identical). So the comparison can fail, and it detects the very regression that amendment 1 removes.
- **M2 pinned (criterion 4).** `test_m3_milestone.py` pins every `COMMITTED_CONFIG` field value, the M2 identity defaults
  (`"IMP-001 M2"`, `"M2_"`, `"imp-001-m2"`, `"imp-001-m2"`, lock off, no identity keys), `HARNESS_VERSION`, and the module constants
  `RESERVATION_NAME`, `ARTIFACT_PREFIX`, `NON_ATTEMPT_PREFIX`, `RUN_RECORD` and `BILLING_ADDENDUM`.
- **M3 values and the pinned packet hash (criterion 5).** `COMMITTED_M3_CONFIG`: milestone `IMP-001 M3`, prefix `M3_`, record-type
  prefix `imp-001-m3`, contract `imp-001-text-v2`, root `C:\Users\User\WorldCraft-Evidence\imp-001-m3` (a configuration value only; the
  directory was not created), pair `("pell_dunmore", "tamsin_vey")`, lock set. The model, `max_tokens`, thinking type, spend cap,
  backstop and rates equal M2's committed values and are placeholders that M3.2 must re-confirm, with pricing re-verified before
  the lock is lifted. **Pinned packet SHA-256: `d45571ca6809856905080c6c05ca06a2091285d21f719aa1fcbf3e221fa2821d`** (47,152 canonical
  bytes), computed offline from the unmodified `proposer/packet.py` at `9d97dbe`. As a control, the same call for Ilse Marrow x Sable
  Quillon returned the committed M2 value `de29933e...b060`. Only the hash was recorded; no packet content was printed or summarized,
  and no fusion idea for the pair was generated or noted.
- **Lock (criteria 6 and the operator's repeat item 10).** With the lock set, `dry_run` and `run` raise `HarnessStop` naming the lock,
  with and without an API key, before the key check, the contract check, the isolation check, the root check, the packet build, any
  connection and any evidence write; the scripted connection factory recorded zero connection attempts and the temporary root stayed
  empty. The committed M3 configuration itself, called directly, stops the same way. **Confirmed again at the command line on the final
  tree:** `dry-run --milestone m3` and `run --authorization-ref X --milestone m3` each exit 2 with the lock message, both with no key and
  with a placeholder key (which was never used for a request, since the stop precedes any connection). The committed M3 configuration
  reads `execution_locked == True`. No option, environment variable or function parameter can clear it.
- **Contract dispatch and malformed output (criteria 7, 8, 9).** With the lock lifted in a test only, by `dataclasses.replace` on a
  temporary-root copy, a mocked complete M3 run validates a synthetic multi-line no-fusion report as VALID under `imp-001-text-v2`; the
  same text is INVALID under the legacy contract. Every file is `M3_`-prefixed, every record type is `imp-001-m3-*`, and the
  reservation, run record, verdict and dry-run report carry `IMP-001 M3` and `imp-001-text-v2`. Malformed synthetic output (missing
  section, bad levels line, unknown property id, truncated stop reason) is INVALID with failed checks recorded and no review files
  written. An unknown contract stops both functions with zero connections and zero files.
- **Isolation (criteria 10, 16).** An M2 reservation does not block M3 in its own root, and the reverse. Overlapping or equal roots are
  refused (case variants, trailing separator, forward slashes, nested folder, parent folders, and now `..` paths that resolve into the
  other milestone's root), as is an M3 store in a root holding `M2_` attempt artifacts. Committed roots are compared as Windows paths,
  case-insensitively, so the answer does not depend on the platform. Locally these ran on Windows only, with the `posixpath` simulation
  described under amendment 2; the Linux CI runner is the confirmation.
- **Selection (criterion 11).** The default resolves to `COMMITTED_CONFIG`; `--milestone m3` resolves to `COMMITTED_M3_CONFIG`; an unknown
  value is rejected by the parser; no CLI option or environment variable reaches the root, pair, packet hash, contract, model, tokens,
  cap, rates or lock (the module has exactly one `os.environ` read, for the API key).
- **Mutation checks (criterion 12, plus the two new ones).** **Sixteen mutations** were applied in turn, each in a fresh throwaway copy
  outside the repository by an exact-match edit that must apply the stated number of times, and **all 16 were caught** by named tests
  in a run of the same 109 tests as the **unmutated control, which passed all 109**. The runner counts a mutation as caught only if the
  same number of tests ran as in the control and no failure is a load or import failure. Mutation, and a test that caught it:
  1 contract pass-through dropped (`test_a_complete_m3_run_is_validated_under_v2_and_recorded_as_m3`); 2 legacy contract hardcoded (same);
  3 lock disabled (`test_dry_run_and_run_stop_on_the_lock_with_or_without_a_key_and_touch_nothing` and 3 others); 4 lock check after the
  API-key check (`test_milestone_m3_exits_2_on_the_lock_even_without_a_key` and 1 other); 5 lock check after the token count
  (`test_a_locked_stop_precedes_the_token_count` and 3 others); 6 M3 prefix collapsed to `M2_` (8 tests, e.g. `test_a_missing_section`);
  7 a `contract` key added to M2 records (`test_m2_records_gain_no_keys` and 3 others); 8 root-overlap guard removed
  (`test_the_harness_refuses_a_root_that_overlaps_another_committed_root` and 1 other); 9 overlap guard made POSIX-path-only, standing in
  for platform `os.path` only (`test_overlap_cases` and 3 others); 10 foreign-artifact guard removed
  (`test_an_m3_store_refuses_a_root_holding_m2_attempt_artifacts` and 2 others); 11 unknown contract accepted
  (`test_an_unknown_contract_stops_before_any_connection_or_write`); 12 an M2 record type changed (`test_m2_records_gain_no_keys` and 1
  other); 13 a CLI option allowed to override the evidence root (`test_no_option_or_environment_variable_reaches_the_configuration` and 1
  other); 14 the `--milestone` default changed (`test_the_default_resolves_to_the_m2_configuration` and 2 others); **15 the symmetric
  foreign-artifact guard re-enabled for M2** (`test_m2_behaves_as_at_the_baseline_in_a_root_holding_m3_attempt_artifacts` and
  `test_m2_run_proceeds_in_a_root_holding_m3_attempt_artifacts`); **16 the parent-directory protection disabled**
  (`test_parent_components_cannot_bypass_the_comparison` and 2 others). **A first run of the original mutation check was vacuous and
  was discarded:** the runner used `python -I`, which removed the working directory from the import path, so every mutation "failed" with an
  import error. The runner was fixed and the control added before any result was taken, and the vacuity guard above was added for this pass.
- **Protected files (criterion 13).** A diff against `9d97dbe` of `proposer/m2_validate.py`, `m2_request.py`, `m2_provider.py`, `packet.py`,
  `proposer/inputs/`, `dev_data/`, `docs/imp_001_m2_measurement_protocol.md`, `fusion_synthesis/`, `fusion_engine/`, `fusion_viewer/`,
  `server.py` and `dashboard.html` is empty, and no existing test file or `m2_support.py` differs.
- **Register prefix.** This register's bytes before the AUTH-020 closure are byte-identical to `docs/authorizations.md` at `9d97dbe`
  (376,964 bytes), checked on the final file; the file is LF, with no CR, and ends with a newline.
- **No provider or network activity (criterion 14).** The only network activity was `git fetch origin` and read-only GitHub metadata
  (PR #27's merge time and head, and the two CI runs cited in the AUTH-020 closure). No Anthropic, token-count or inference endpoint was
  contacted, `ANTHROPIC_API_KEY` was not set to a real key or used for a request, and every test blocks real sockets. Nothing under
  `C:\Users\User\WorldCraft-Evidence\` or `C:\Users\User\Desktop\m2-review-pack\` was created, read or listed, the DEV-CHAR-001 evaluation
  key was not opened, and no M2 evidence was read, copied or replayed.
- **Forbidden-token scan (criterion 17).** The existing scan in `test_m2_evidence.py` passes unedited, and the new tests repeat it over the
  six scanned modules. The scanned modules contain no `rmtree`, `.unlink(`, `os.remove`, `os.rename`, `shutil.move` or `os.replace`, and
  `m2_evidence.py` still has exactly one `os.unlink(`.
- **File hashes at this record.**
  `proposer/m2_config.py`: 7,822 bytes, SHA-256 `0f885defb627e224fc26c694bfc046c6c387e6760c9129cfd427cd52f7cf0de6`.
  `proposer/m2_evidence.py`: 10,072 bytes, SHA-256 `3a84152dade2e36afc647e8bd3c0661bad49e978267ae2604e286106ebbe30f4`.
  `proposer/m2_harness.py`: 20,258 bytes, SHA-256 `05f52ba3b366ecb4c24e94d09be6f6607df8d872eeebfbbc9457241f676be7ee`.
  `proposer/tests/test_m3_milestone.py`: 30,376 bytes, SHA-256 `41a9ef35e0502fb915260aa72c11d4da281eb9e3c0316dd350404070f5df63fd`.
  All four are LF, ASCII only, and parse under the 3.10 grammar. The hash of this register cannot be stated inside it; it is in the
  operator report, together with the hash of the regenerated full-diff patch.
- **Implementation choices to review.**
  - **R1 representation.** Six fields were added to `M2Config`, all with M2-preserving defaults: the four identity parts (`milestone_label`,
    `file_prefix`, `record_type_prefix`, `contract`) plus `record_milestone_identity` (whether records add `milestone` and `contract` keys;
    false for M2, which keeps M2 records key-for-key unchanged) and `execution_locked`. `EvidenceStore` takes keyword-only `file_prefix` and
    `milestone` with M2 defaults, and derives the reservation and dry-run names from the prefix.
  - **Guard order** in `dry_run` and `run`: lock, contract check, API-key check, isolation check, root verification. Only the first two are new
    in front of the existing key check, and both pass for M2.
  - **Isolation compares milestone labels.** A configuration is checked against every committed configuration with a different `milestone_label`,
    so a test or library caller that swaps the root keeps the label and is still checked against the other milestone's committed root.
  - `COMMITTED_CONFIGS` is a read-only mapping, and `roots_overlap` lives in `m2_config.py`, the reviewed place for roots.
  - **M3 reservation keys.** The reservation already had a `milestone` key (now the configured label); an M3 reservation adds `contract`.
    The run record, verdict and dry-run report add both keys for M3 only.
  - An unknown contract raises `HarnessStop`, not the `ValueError` that `validate_output` raises, so the CLI reports it as a clean stop.
  - The now-unused `RESERVATION_NAME` import was removed from `m2_harness.py`; the constant stays exported from `m2_evidence.py`.
- **Limits and deviations that stand.**
  - After this entry merges, M3 still cannot execute: the lock, the missing evidence root and the absence of an M3.2 authorization each stop it
    independently. The M3 model, token ceiling, spend cap and rates are M2's placeholders. The successor contract's limits recorded in AUTH-020
    carry over unchanged. A VALID result means mechanical validity only.
  - The overlap guard resolves `..` lexically. It does not resolve symbolic links, junctions, 8.3 short names or UNC aliases; the existing
    root verification rejects links, junctions and redirected roots, and no other alias form is handled by the guard. It is also fail-closed in
    one corner: an M2-labeled configuration whose root is written as `<M3 root>\..\<M2 root>` is judged by the as-written form too and is
    refused, although it resolves to the M2 root. No committed or test root is written that way.
  - Criterion 16 is confirmed locally on Windows and by the `posixpath` simulation only; the Linux runner has not run it. No Python 3.10 or
    3.11 run locally either. CI is the confirmation for both.
- **What was not done.** Nothing was committed, pushed, merged or opened. No model, token-count or inference call was made. The M3 execution
  lock was not lifted outside a test's temporary copy. The real M3 evidence directory was not created.

AUTH-021 is exercised in Stage 1 only, locally; its Status line now reads as the operator directed in amendment 3. The pull request, the CI
results and the merge are separate acts that follow the operator's explicit approval; the merge and the closure record are the operator's.

---

### AUTH-021 closure

**Status: AUTH-021 SPENT AND CLOSED.** Merged as `a1bcb8d` (PR #28, merge commit, 2026-12-06 04:31:13 UTC, per GitHub).
**PR:** head `332669de43c75ecb7eea663b7e033d92eed2a0e8`; PR CI run 47606965392 concluded `success` on Python 3.10, 3.11 and 3.12 (per GitHub, read 2026-12-07).
**Suite:** the implementer ran the full suite on `main` at `a1bcb8d`: 732 tests OK; the `main` CI run on `a1bcb8d` concluded `success` on Python 3.10, 3.11 and 3.12 (run 47608614645, per GitHub, read 2026-12-07).
**Recorded:** 2026-12-07 23:11:20 -0500 (machine clock).

AUTH-021 has been exercised in full and holds no remaining authority. This record authorizes nothing further. It supersedes the entry's earlier status line without editing that line.

---

# AUTH-022 — IMP-001 M3.2: protocol, lock lift and the single Pell × Tamsin run

**DRAFT v4, 2026-12-07. Unsigned. For joint review by the operator, Claude and ChatGPT. This draft authorizes nothing.**

Supersedes:
- draft v3: SHA-256 `737a6ba4dd52a7d0d97255b87ba22d7600908e02035beeecc6070f6fa9ce5384`, 52,084 bytes;
- draft v2: SHA-256 `568eb75e785db0c97cc9ee2ad2198fa2779519652c47563fec22028f1a237975`, 40,459 bytes;
- draft v1: SHA-256 `d16bb1cb1ff56e7b873753d9ae56b91cb822e52e8bfd883dbfbadadcc966cef6`, 26,504 bytes.

Part 10 lists the v3 changes. Part 11 lists the v4 changes.

**Basis.** All code references were read from a fresh clone of `main` at `a1bcb8d` (the AUTH-021 merge, PR #28):
- `proposer/m2_config.py`
- `proposer/m2_harness.py`
- `proposer/m2_request.py`
- `proposer/m2_provider.py` (`transmit`, `send_generation`, `count_input_tokens`, status constants)
- `proposer/m2_evidence.py`
- `proposer/tests/m2_support.py` (`FakeConnection.request` records the body it receives)
- `proposer/tests/test_m2_provider.py` and `test_m2_harness.py` (the existing retry tests)
- `requirements.txt` (no third-party dependencies)
- `.gitignore`
- `docs/imp_001_m2_measurement_protocol.md` (rev 2.1)
- the AUTH-021 entry in `docs/authorizations.md`

Values marked **[FILL]** are taken when the act is performed. They are not invented here.

**Signatures and hashes are detached.**
- A "signed" record carries the operator's name and date.
- A record never contains its own SHA-256. A record is "hashed" when its finalized bytes are hashed and that hash is written into a *later*, separate record: an attestation, a later act, or the register.
- Once a record has been hashed, it is never edited.

```
Authorizes:        IMP-001 M3.2, in three gates, each signed separately and executed in order:
                   Gate A  one PR. It adds the M3 measurement protocol and the M3 lock change
                           (dry run enabled, generation still locked). It also adds M3-only
                           re-verified rates, the pinned request-body hash, the coded 25%
                           input-token headroom check and M3 retry-boundary tests, and records
                           the AUTH-021 closure and this entry.
                   Gate B  one free dry run (token count only) into an evidence folder that the
                           operator creates.
                   Gate C  a signed Gate C authorization; one small PR that clears the
                           generation lock and records the Gate B evidence hashes; then a signed
                           Gate C execution record and the single paid Pell Dunmore x Tamsin Vey
                           attempt.
Package rule:      Issuing AUTH-022 means signing Gate A. Gates B and C have no force until each
                   is signed in its own operator act, and each can be signed only after the
                   previous gate's completion record exists. No gate's signature authorizes any
                   act of a later gate.
Does not:          amend IMP-001 M2 (verdict INVALID, evidence sealed, attempt consumed); rule on
                   the Invented Bridge / Test 4 question; adopt Option C; authorize rendering;
                   touch the seven reserved pairs; authorize any second M3 attempt or a
                   replacement milestone; authorize the closure PR described in C.6 (that PR
                   needs its own authorization).
Granted at:        2026-12-07 13:32 America/New_York
```

---

## Part 1 — Fixed parameters (frozen by this entry)

| Item | Value | Where it is enforced |
|---|---|---|
| Pair | `("pell_dunmore", "tamsin_vey")` | `COMMITTED_M3_CONFIG.pair`; `run()` refuses any other pair |
| Packet SHA-256 | `d45571ca6809856905080c6c05ca06a2091285d21f719aa1fcbf3e221fa2821d` | pinned since AUTH-021; `run()` stops before reservation on a mismatch |
| System prompt SHA-256 | `80361f93c11ac4ad3d15e16eb90fbf1e55e8e83f3d0e780d4a89c38061bb0210` | constant in `m2_request.py`, unchanged since M2 |
| Generation request body SHA-256 | `0dc07145c4cbd2cac85c675a4c10d0227d91e5ff1a6d05be851e9fa11c68e22f`, 51,187 bytes | new pin (Gate A). Checked before the token count and before reservation. The bytes handed to the transport are tested against it (A.3.6). |
| Model ID | `claude-opus-5-5` | committed config. The response's `model` field is checked at review (§2.5). |
| `max_tokens` | 64,000 | committed config |
| Thinking | `{"type": "adaptive"}`; temperature and every other sampling parameter omitted | `build_request` |
| Stream | true | `build_request` |
| Output contract | `imp-001-text-v2` | committed config. An unknown contract stops the run before any call. |
| Spend ceiling | $2.00, an estimated pre-send upper bound | `enforce_spend_guard`, fail-closed, unchanged |
| Input-token headroom | 1.25 × counted input × input rate + `max_tokens` × output rate must be ≤ $2.00, i.e. counted input ≤ 144,000 | new M3-only check in `run()`, against the run's own recount, before reservation (Gate A) |
| Prepaid backstop | $5 | independent of the guard; Gate C precondition C.2.7 |
| Rates | $4.00 / MTok input, $20.00 / MTok output, verified 2026-12-06 | new M3-only `Rates` object (Gate A) |
| Retries | at most 2, and only after a proven pre-transmission failure (D2: Option 1, operator decision 2026-12-07) | `send_generation`, `max_retries = 2`; boundary tests in A.3.9 |
| Interpreter invocation | `python -E -s -S -X "pycache_prefix=<fresh empty folder>"` | Gate B and Gate C commands; environment check E1–E4 (§B.1.5); `proposer/m3_env_check.py` (Gate A) |
| Evidence root | `C:\Users\User\WorldCraft-Evidence\imp-001-m3` | committed config; created by the operator in Gate B only |

**How the hashes were obtained.** Claude computed the three hashes offline on 2026-12-06 from the clone at `a1bcb8d`, using the unmodified `build_packet` and `build_request` and no network call. Each is checked again at three later points, and a mismatch at any of them is a stop condition:
- Gate A recomputes them independently.
- The operator recomputes the request-body hash on his Windows checkout at Gate B (B.1.3).
- The operator recomputes it again at Gate C (C.2.4).

**Scope of the freeze.** Changing any of the following changes the request-body hash and is outside this authorization: the pair, the character JSON, the REQ-001 text, the schema, the system prompt, the model, `max_tokens`, the thinking setting or the contract.

**Identity of what was approved.** The approved protocol and implementation can be identified independently of this document:
- The Gate B record, the Gate C authorization and the Gate C execution record each carry the protocol file's SHA-256 and the Gate A merge commit.
- The Gate C execution record also carries the Gate C merge commit.
- The run record's `repo_commit_sha` identifies the checkout the run used, which is the Gate C merge commit. The Gate A commit and the protocol hash stay traceable through the operator records.

---

## Part 2 — IMP-001 M3 measurement protocol (committed by Gate A as `docs/imp_001_m3_measurement_protocol.md`)

**Status line for the committed file:** REVIEWED PROTOCOL for IMP-001 M3. This is not an authorization. Its presence in the repository grants no permission to call any API, spend money or run the proposer. Execution happens only under AUTH-022 Gates B and C.

### 2.1 Scope

- Exactly one transmitted generation request, on one pair: Pell Dunmore × Tamsin Vey. Then stop for review.
- The model input is the M1 packet plus the unchanged, pair-neutral system prompt.
  - Nothing sent to the model suggests, hints at or ranks a fusion mechanism.
  - The reasons for choosing the pair, and any content of the DEV-CHAR-001 evaluation key, stay out of every model input.
- No rendering. No re-runs, prompt edits or best-of-N.
- Partial blinding is disclosed. The operator knows the authored Pell × Tamsin design. The proposer and the primary reviewer do not.

### 2.2 Research question (carried forward from AUTH-021 unchanged)

Can WorldCraft independently generate a defensible, genuinely emergent fusion without access to an existing authored solution, and how does its result compare with that solution after independent evaluation? Matching the authored design is not scored as better than producing a different defensible fusion.

### 2.3 Verdicts, outcome classes and classification authority

The three verdicts are kept from M2. They are recorded separately and never merged:
- **VALID**: decided by the script, under `imp-001-text-v2`.
- **DEFENSIBLE**: decided by review.
- **CREATIVE**: decided by the operator.

M2 protocol §§2–4 apply unchanged except where this protocol says otherwise.

Outcome classes (carried forward from AUTH-021 unchanged):

1. defensible and resembling the design (independent convergence);
2. defensible and different (independent exploration);
3. mechanically valid but creatively unsuccessful;
4. mechanically valid, justified no-fusion;
5. mechanically invalid.

Inputs to classification. Each is fixed in its own record and never edited afterwards:

| Input | Source |
|---|---|
| VALID | the harness verdict |
| DEFENSIBLE | the blind primary review, with the secondary review recorded beside it |
| CREATIVE | the operator's CREATIVE record, written after both review records are hashed and before the reveal |
| Resemblance | the post-reveal comparison record |

**Assignment rules (D6 as amended; D8 Option B, operator decision 2026-12-07):**

- **Class 5** comes from VALID alone. A complete response that is a refusal, or that ends with `stop_reason = max_tokens`, is scored by the validator and is class 5, as in M2.
- **Class 4**: a VALID no-fusion report whose rejection reasons the blind primary review finds true.
- **Class 3** in this experiment means *mechanically valid but not defensible*. That covers a VALID no-fusion report whose rejection reasons do not hold, and a VALID proposal that fails DEFENSIBLE. The class wording is unchanged; this rule only fixes how it is applied.
- **A VALID proposal that passes DEFENSIBLE is class 1 or 2.** The comparison record decides which.
  - CREATIVE never changes the class.
  - If CREATIVE is "no", the class carries the annotation "creatively unsuccessful".
  - Every report that states the class also states the annotation.
- **Final classification authority.** The operator assigns the final class in a separate, signed **Classification Record**.
  - It cites the hash of every input record and applies the rules above.
  - Where inputs conflict, it states the conflict and the rule applied.
  - It does not alter, restate or overrule any underlying judgment.
  - Where the primary and secondary reviews disagree on DEFENSIBLE, the blind primary review governs and the disagreement is quoted (§2.6 step 6).
- **Run status is separate from outcome class.** If the single attempt produces no complete response for the validator, the class is "not assigned — no evaluable output", and the attempt is consumed. This covers `AMBIGUOUS`, a cut-off stream, `HTTP_ERROR` after transmission, and `NO_OUTPUT_PRE_TRANSMISSION_EXHAUSTED`. It adds no sixth class.

### 2.4 Invented Bridge clause (carried forward from AUTH-021 unchanged; procedure added)

> If the Invented Bridge / Test 4 question becomes relevant, the affected semantic judgment stays unresolved until an explicit ruling is recorded. That ruling may not use the evaluation key as its basis.

Procedure:

1. A reviewer who meets the question marks Test 4 `UNRESOLVED — INVENTED BRIDGE`, records the reasoning on both readings, and makes no judgment that depends on Test 4.
2. **While any Invented Bridge judgment remains unresolved, the reveal (§2.6 step 5) and the Classification Record do not take place.** A judgment is resolved once the signed ruling exists and the reviewer's addendum (step 4) is hashed. The original marked record is preserved unchanged.
3. The ruling is a separate operator act, outside AUTH-022.
   - It is written as a general rule about disclosed Invented Bridges and Test 4, citing REQ-001 and the Fusion Engine Spec, with no reference to the authored Pell × Tamsin design.
   - **It must be recorded, signed and hashed before anything that depends on it proceeds.**
4. Each affected reviewer then completes the open judgment in an addendum. The original record stays unchanged, and the addendum cites the ruling's hash.
5. Only then does the review order continue.

### 2.5 Reproducibility record and model attribution

M2 protocol §5 applies unchanged: the checklist, the run record written before parsing, the PENDING billing addendum, the allowlisted headers and the secret scan.

At review, the response's own `model` field is compared with `claude-opus-5-5`. A mismatch:
- does **not** authorize a retry or any further attempt;
- does **not** invalidate, alter or remove any preserved evidence;
- does **not** by itself change the VALID verdict, or any review judgment of the output as an artifact;
- **suspends any claim that `claude-opus-5-5` was evaluated** until the discrepancy is resolved in a separate, signed operator record.

The output's validity and the attribution of that output to the authorized model are recorded separately. The Classification Record and every report state the attribution status.

### 2.6 Review order, reviewer isolation and key custody (carried forward from AUTH-021; procedure added)

1. **Blind primary review (Claude), with isolation.**
   - The review runs in a **claude.ai incognito chat, outside the Worldcraft Visuals Project**. That means no Project knowledge files, no Project or account memory, and no past-chat search or retrieval.
   - Web search and connectors are not used.
   - If incognito is unavailable, the operator uses a new chat outside any Project, with memory and chat search turned off in Settings, and discloses the substitute in the review record.
   - The review record also discloses what cannot be isolated: the model's general training, and the profile rows Claude saw on 2026-12-07 (D7, Part 7). Those rows are packet content in any case.
   - The operator supplies the materials in this order:
     1. `M3_REVIEW_CARD.json` alone, or `M3_REVIEW_NO_FUSION_REPORT.json`;
     2. after Claude records its own judgment, `M3_REVIEW_DECLARATIONS.json`;
     3. then `M3_PACKET.json`, `M3_OUTPUT_TEXT.txt` and `M3_VERDICT.json` as needed.
   - Claude follows M2 protocol §4 steps 1–4.
   - The operator saves the record as a file, then signs, dates and hashes it.
2. **Secondary review (ChatGPT).**
   - Same materials and order, without Claude's record.
   - Labeled as made by a reviewer exposed to the authored solution.
   - Recorded and hashed.
3. **CREATIVE record (operator).** Written after both review records are hashed, without changing either of them. Signed and hashed.
4. **Review index.** Before any reveal, the operator writes one index file outside the evidence folder. It lists the hashes of the two review records, the CREATIVE record and any Invented Bridge ruling with its addenda.
5. **Reveal and comparison.** Blocked while §2.4 applies.
   1. The operator re-hashes the key's reference copy and confirms it still equals the AUTH-021 value (`810F9892…1DB9`; the full value is in AUTH-021 (d)).
   2. The operator gives Claude **the Pell × Tamsin section only**, as text. The SHA-256 of that text, exactly as given, is recorded.
   3. Claude writes a separate comparison record that settles resemblance (class 1 or 2). It changes no earlier record.
6. **Disagreements.** Where the two reviews disagree, the blind primary review is the record of the experiment's independent judgment. The secondary review's disagreement is preserved, not averaged and not resolved.
7. **Classification Record.** Written by the operator under §2.3, after step 5.
8. **Custody.**
   - The full key stays in the `m2-review-pack` folder. It is never uploaded to any Claude chat, to the Project or to Claude Code.
   - **The only permitted disclosure is the narrow exception in step 5.2:** the Pell × Tamsin section, as text, to the reviewer conducting the comparison, after steps 1–4 are complete and §2.4 is clear.
   - Nothing else from the key is disclosed to anyone before the Classification Record exists.
   - A hash mismatch at step 5.1 is recorded as a custody breach before anything else proceeds.
9. **Operator role.** Authorizes and holds custody. Does not steer the prompt, influence the two reviews or choose among attempts.

### 2.7 Attempts and retries (D2: Option 1, operator decision 2026-12-07)

- The proposer gets **one transmitted generation request**. Any output counts as the attempt, including refusals and truncation.
- There are no SDK or client retries. The harness uses standard-library `http.client` with `auto_open` off; this is tested in `test_http_client_cannot_reconnect_and_resend_on_its_own`.
- **This is a declared exception to the operator's earlier literal instruction "disabled automatic retries."** The harness may retry automatically at most twice inside one invocation, and only when it proved at its own connect step that no request byte was sent.
- It never retries after transmission began, after an uncertain transmission state, or after any HTTP error response. Those cases are recorded as `AMBIGUOUS` or `HTTP_ERROR`, and the run stops.
- Both reviewers support this exception, on the condition that the M3 retry-boundary tests in A.3.9 exist. The operator adopted it on 2026-12-07.
- A new invocation never resumes or retries an existing reservation. `M3_RESERVATION.json` blocks M3 permanently.

### 2.8 Preservation, stop procedures and sealing

Nothing in the evidence folder is ever deleted, renamed, edited or reconstructed. Every operator record named below lives **outside** the folder, in `C:\Users\User\WorldCraft-Evidence\`, and is SHA-256 hashed when written.

**(a) Failed dry run (Gate B)**

- **A stop before any file is written** (lock, contract, key, isolation or root): the operator saves the full stderr in `AUTH-022_GateB_stop_<n>.md`.
- **`CountTokensStop`**: the harness writes an `M3_DRYRUN_*.json` report with `status STOPPED`. The report is kept, and the operator also records the stderr.
- **A dry run that completes but fails acceptance (B.3)**: the report is kept, and Gate B is not passed.
- **Repeats**: at most two further dry runs. Each needs a short signed operator note, made before the repeat, naming the cause and the fix.
  - A **local fix** needs only that note. A local fix changes no tracked file, no committed configuration and no interpreter installation. Examples: opening a fresh PowerShell session; using a new, empty cache-prefix folder; moving an unexpected untracked file out of the repository after recording its name and SHA-256.
  - Any other fix is outside AUTH-022. It needs a reviewed amendment, and then Gate B restarts.
- Dry-run files never block the milestone. Gate C relies only on the report that the Gate B record names.

**(b) Stopped before reservation (Gate C)**

- `run()` writes nothing in the folder. This covers stops at any of: either lock, contract, key, isolation, root, pair, packet pin, request-body pin, token count, spend guard, headroom.
- The operator saves the stderr in `AUTH-022_GateC_stop_<n>.md`.
- The milestone is not consumed.
- A further invocation needs a new signed Gate C execution record (C.2.8) naming the cause and the fix. It is never automatic. Local fixes, as defined in (a), are allowed. A cause that needs any other change is outside AUTH-022.

**(c) Pre-transmission retries exhausted**

- Status `NO_OUTPUT_PRE_TRANSMISSION_EXHAUSTED`. The reservation exists, and $0 was spent on generation.
- The harness writes the run record, the attempt logs, the PENDING billing addendum and the verdict file. These are kept as written.
- **The milestone is consumed, and M3 closes with this run status and no outcome class.**
- A replacement run would need a new authorization under a new milestone identity, outside AUTH-022.

**(d) Incomplete evidence after reservation**

This covers any stop after `M3_RESERVATION.json` exists but before every expected file exists: an `EvidenceError`, a `SecretDetected` refusal, a crash or a power loss.

1. Touch nothing in the folder.
2. Write `AUTH-022_GateC_incident.md`, containing:
   - the full stderr, or a statement that it was not available (for example after a crash or power loss);
   - the folder listing, with the size and SHA-256 of every file;
   - the time;
   - any provider request ID shown in an attempt log.
3. Check the provider Console usage for the run window, and record whether a generation was billed. This is an observation, not a reconstruction.
4. The milestone is consumed.
5. The attempt is **NOT REPRODUCIBLE** if any item on the M2 §5 checklist is missing.
6. Review proceeds only if `M3_RUN_RECORD.json` and the output text exist. Otherwise the run status is recorded and no class is assigned.

Known edge: if the model's output contains the literal provider key prefix `sk-ant-`, the secret scan refuses to write that file. The secret rule wins. The incident record states this, and the raw response is lost by design.

**(e) Sealing after any reserved run: procedural and tamper-evident, not immutable**

1. Immediately after the run, the operator writes `AUTH-022_GateC_manifest.md`. It lists the name, size and SHA-256 of every file in the folder.
2. The operator sets the read-only attribute on the folder's files. **This guards against accidental edits only; it is not proof of immutability.**
3. The operator copies the folder and the manifest to a second location that is not on the laptop's internal drive, and checks that the copy's hashes match the manifest.
4. The manifest's own SHA-256 is recorded in a separate signed completion note (`AUTH-022_GateC_completion.md`) and, later, in the register by the closure PR (C.6).
   - That makes the git history an independent reference copy of the manifest hash.
   - Any later doubt is settled by re-hashing against both references.
5. If a second location is not available, the operator records that, and the seal rests on the manifest and the register entry alone.

---

## Part 3 — Gate A: protocol, locks, rates, pin, headroom, retry tests, closure (one PR)

### A.0 Starting point

The implementer starts from `main` at `a1bcb8d`, reached by a `git fetch origin` that the operator authorized and a fast-forward of the local `main`. If `origin/main` has moved past `a1bcb8d`, stop and report. The operator decides whether to rebase this entry.

### A.1 Scope (target files)

1. **`docs/imp_001_m3_measurement_protocol.md`** (new): Part 2 of this entry, as approved.
2. **`proposer/m2_config.py`.** Every new field defaults to the value that preserves M2.
   - New `M3_RATES = Rates(Decimal("4.00"), Decimal("20.00"), source=<pricing URL>, verified_on="2026-12-06", verified=True)`, and `COMMITTED_M3_CONFIG.rates = M3_RATES`. **`COMMITTED_RATES` (M2) stays `verified_on="2026-11-15"`.**
   - New field `generation_locked: bool = False`. For M3: `execution_locked=False`, `generation_locked=True`.
   - New field `expected_request_body_sha256: Optional[str] = None`. M3 sets the Part 1 value.
   - New field `input_token_headroom_factor: Optional[Decimal] = None`. M3 sets `Decimal("1.25")`.
   - M3 `max_retries` stays 2, inherited and unchanged.
   - The "PLACEHOLDERS" comment is replaced by a statement that M3.2 confirmed the values under AUTH-022.
3. **`proposer/m2_harness.py`**
   - **Generation lock.** The first action of `run()`: if `generation_locked` is set, raise `HarnessStop` naming the generation lock. This comes before `_assert_unlocked`, the key check and everything else. **`dry_run()` does not consult it.**
   - **Request-body pin.** In both `run()` and `dry_run()`, after the request is built and before the token count: if `expected_request_body_sha256` is set and differs from `bundle.generation_sha256`, `run()` raises `HarnessStop`. `dry_run()` records `request_body_sha256_matches_expected`, for M3 only.
   - **Headroom.** In `run()`, after `enforce_spend_guard(report)` and before `store.reserve(...)`:
     - if `input_token_headroom_factor` is set, compute in `Decimal`, using **this run's own recount**: `headroom_bound = (factor × counted_input × input_rate + max_tokens × output_rate) / 1,000,000`;
     - if `headroom_bound > spend_cap_usd`, raise `HarnessStop`;
     - the M3 reservation records an `input_headroom` object (factor, counted input, bound, cap, passed);
     - `dry_run()` reports the same object, for M3 only;
     - **`m2_request.py` is not touched.**
4. **`proposer/m3_env_check.py`** (new; standard library only; the B-03 control). Run as a module, it:
   - imports `proposer.m2_harness`;
   - checks that `sys.flags.ignore_environment`, `sys.flags.no_user_site` and `sys.flags.no_site` are all set, and that `sys.pycache_prefix` is set to an existing folder outside the repository;
   - checks every loaded module that is not in the standard library:
     - its `__file__` ends in `.py` and lies inside the repository;
     - its loader is a source loader, not `SourcelessFileLoader`;
     - its `__cached__`, if present, lies under `sys.pycache_prefix`;
   - prints a JSON report: Python version, executable, flags, prefix, and the module list with each module's file and cached path;
   - exits 0 only if every check passes, and 1 otherwise.

   It writes nothing except what Python itself writes into the prefix folder. The decision logic lives in a pure function that takes the module list, the prefix and the repository root, so it can be tested with synthetic modules.
5. **`proposer/tests/`**
   - **Every behavior test sets both locks explicitly.** Tests are built with `dataclasses.replace(COMMITTED_M3_CONFIG, execution_locked=..., generation_locked=..., evidence_root=<tmp>, ...)`. This applies to new tests and to the existing `M3TestCase.setUp` (edit T-1). No behavior test depends on the committed lock state (B-04).
   - **`test_m3_committed_state.py`** (new). The only file that reads the committed M3 lock state (A.3.2). Gate C and the closure PR edit only this file.
   - **New `test_m3_env_check.py`.** It has two parts:
     - unit tests of the pure check: a clean source module passes; each of the following fails: a sourceless `.pyc`, a module outside the repository, a `__cached__` path outside the prefix, a missing flag;
     - one subprocess test that runs `sys.executable -E -s -S -X pycache_prefix=<new temp folder> -m proposer.m3_env_check` from the repository root and expects exit 0.
   - **Predeclared edits to existing AUTH-021 tests in `test_m3_milestone.py`.** These are required because those tests assert the committed lock state, which Gate A changes (N-01). No other existing assertion is edited:
     - **T-1** `M3TestCase.setUp`: add `generation_locked=False` next to the existing `execution_locked=False`.
     - **T-2** `M3Config.test_values`:
       - remove `self.assertTrue(c.execution_locked)`;
       - remove `"rates"` from the equal-to-M2 loop;
       - add assertions that the M3 rates equal M2's input rate, output rate and source, with `verified_on == "2026-12-06"` and `verified is True`.
     - **T-3** `LockTests.test_the_committed_m3_configuration_stops_before_looking_at_its_root`: removed. Its coverage moves to `test_m3_committed_state.py`.
     - **T-4** the CLI test `test_milestone_m3_exits_2_on_the_lock_even_without_a_key`: removed. Its coverage moves to `test_m3_committed_state.py`.
     - **T-5** `test_no_option_or_environment_variable_reaches_the_configuration`: remove only its final line, `self.assertTrue(COMMITTED_M3_CONFIG.execution_locked)`. Its coverage moves.
   - New tests may be appended to `test_m3_milestone.py`. Every other existing test file is unedited.
6. **`docs/authorizations.md`**: append, in order, the AUTH-021 closure (A.4), this entry, the operator statement and the Stage 1 record.

**Protected (the diff must be empty):**
- `m2_validate.py`, `m2_request.py`, `m2_provider.py`, `m2_evidence.py`, `packet.py`;
- `proposer/inputs/`, `dev_data/`;
- `docs/imp_001_m2_measurement_protocol.md`;
- `fusion_synthesis/`, `fusion_engine/`, `fusion_viewer/`;
- `server.py`, `dashboard.html`;
- every byte of the register before the appended text.

**New scope compared with v2:**
- the M3 retry-boundary tests (A.3.9);
- the transport-bytes test (A.3.6);
- the A.0 starting-point check.

**New scope compared with v3:**
- `proposer/m3_env_check.py`, a new standard-library module that is used only by the operator's environment check and never by the harness;
- its tests;
- the predeclared edits T-1 to T-5 to existing AUTH-021 tests.

The harness gains no production code beyond v2.

### A.2 Stages, approvals and network permissions

| Stage | Permitted network activity | Other limits |
|---|---|---|
| **Stage 1** (Claude Code, local, branch `auth-022-m3-2`) | `git fetch origin`; read-only GitHub metadata (`gh pr view`, `gh run view`); read-only HTTPS reading of the provider's public documentation pages under `docs.claude.com` / `platform.claude.com` (for A2) | No commit, push or PR. No `api.anthropic.com` request of any kind. |
| **Stage 2** (only after the operator explicitly approves the Stage 1 report in writing) | `git push` of the branch; **creating the PR** (a GitHub write); read-only GitHub metadata | No merge; no other GitHub write. |
| **Merge** | the operator only | — |
| **Every stage** | — | No request to any Anthropic API endpoint. Reading public documentation is not an API call. `ANTHROPIC_API_KEY` is neither set nor used. |

**Gate A is complete when** the `main` CI run on the merge commit concludes `success` on Python 3.10, 3.11 and 3.12.

**Files the implementer must not create, read or list:**
- anything under `C:\Users\User\WorldCraft-Evidence\` or `C:\Users\User\Desktop\m2-review-pack\`;
- the evaluation key.

### A.3 Acceptance criteria

1. **M2 equivalence.**
   - Every AUTH-021 M2-equivalence test passes unedited.
   - M2 file names, record types, key sets, key order and values are unchanged, including `rates_verified_on = 2026-11-15`.
   - M2 reservations and dry-run reports gain no `input_headroom` key and no `request_body_sha256_matches_expected` key.
2. **Committed-state test.** `test_m3_committed_state.py` has one function, `test_m3_committed_lock_state`. It asserts:
   - (i) `execution_locked is False`, `generation_locked is True`, `max_retries == 2` and `rates.verified_on == "2026-12-06"`;
   - (ii) `run()` on the committed M3 config, with and without a key, raises `HarnessStop` naming the generation lock, with zero connections and zero files;
   - (iii) `dry_run()` on the committed M3 config, with only `evidence_root` swapped for a temporary root and a mocked count endpoint, completes with exactly one count-tokens connection and zero generation connections;
   - (iv) through the CLI, with no API key:
     - `run --authorization-ref T --milestone m3` exits 2 with a message naming the generation lock;
     - `dry-run --milestone m3` exits 2 with the "no API key" message.

   The replacement text for Gate C and for the closure is fixed in advance, in C.1.2 and C.6.
3. **Generation lock.** With both locks set explicitly (`execution_locked=False`, `generation_locked=True`), `run()` stops as its **first** action: before the key check, root verification, packet build, any connection and any file write.
4. **Dry run unaffected.** With both locks set explicitly (`execution_locked=False`, `generation_locked=True`), `dry_run()` completes and writes exactly one `M3_DRYRUN_*.json` showing:
   - `rates_verified_on = 2026-12-06`;
   - `packet_sha256_matches_expected = true`;
   - `request_body_sha256_matches_expected = true`;
   - `input_headroom.passed = true`.
5. **Request-body pin.** With both locks cleared explicitly, a request body that differs by one byte stops before the token count, with zero count connections and no reservation.
6. **Transport bytes (AC-02).** With both locks cleared explicitly, and the committed pair and packet, a mocked complete M3 run must show all of the following:
   - the `body` recorded by `FakeConnection.request` for the single generation request has SHA-256 equal to the Part 1 pin and is exactly 51,187 bytes;
   - the count-tokens request body is exactly `bundle.count_bytes`;
   - the reservation's `request_body_sha256` and `M3_REQUEST_BODY.json` both equal the pin.

   The implementer also reports, with file and line references, whether `transmit()` passes `body` to `conn.request` unchanged. Claude's reading at `a1bcb8d`: `run()` passes `bundle.generation_bytes` to `send_generation`, which passes it to `transmit`, which calls `conn.request("POST", path, body=body, headers=headers)`. No provider change is requested unless that reading turns out wrong; if it does, stop and report. Correspondence below `http.client` (socket bytes) is assumed, not tested (assumption A8).
7. **Headroom.** With both locks cleared explicitly and a mocked recount:
   - 144,000 tokens passes, and the reservation records `input_headroom.passed = true`;
   - 144,001 tokens raises `HarnessStop` after the count and before reservation, with zero generation connections and no reservation file;
   - 180,000 tokens passes the existing $2 guard but fails headroom.
8. **Negative controls.** Each of the following changes must make at least one test fail:
   - the generation lock removed;
   - the generation lock moved after the key check;
   - the generation lock applied to `dry_run()`;
   - the request-body check removed;
   - the headroom check removed;
   - the headroom check moved after `store.reserve`;
   - M3 rates pointed back at `COMMITTED_RATES`;
   - `execution_locked` left `True`;
   - M3 `max_retries` changed to 0 or 3;
   - `m3_env_check` made to accept a sourceless module, a module outside the repository, or a `__cached__` path outside the prefix;
   - any behavior test made to inherit a lock from `COMMITTED_M3_CONFIG` instead of setting it, checked by flipping each committed lock in a temporary copy (only `test_m3_committed_state.py` may fail);
   - the transport body altered by one byte after hashing.
9. **M3 retry boundaries (D2 condition).**
   - The existing M2-config tests are cited by name, and they pass unedited:
     - `test_m2_provider.py`: `test_connect_failures_are_retried_at_most_twice_then_stop`, `test_a_connect_failure_then_success_sends_exactly_one_generation_request`, `test_retries_come_from_the_config_not_a_hidden_default`, `test_every_post_transmission_failure_stops_after_exactly_one_send`, `test_an_explicit_http_error_is_not_retried`, `test_a_connection_exception_alone_is_not_proof_of_non_transmission`, `test_http_client_cannot_reconnect_and_resend_on_its_own`, `test_retry_follows_the_durable_log_and_never_precedes_it`, `test_if_the_outcome_log_fails_there_is_no_retry`;
     - `test_m2_harness.py`: `test_a_retry_after_a_proven_non_transmission_is_logged_in_the_durable_reservation_trail`, `test_an_http_error_is_recorded_and_not_retried`, `test_an_ambiguous_stream_is_recorded_as_ambiguous_with_the_partial_bytes_and_stops`, `test_exhausted_pre_transmission_retries_are_recorded_with_no_response_and_still_block`.
   - **New M3 equivalents.** Both locks cleared explicitly, temporary root, `M3_`-prefixed files, `imp-001-m3-*` record types:
     - three connect failures give `NO_OUTPUT_PRE_TRANSMISSION_EXHAUSTED`, 3 connects, 0 requests, a reservation present, and a second invocation stops on the reservation;
     - one connect failure then success gives exactly one generation request;
     - each post-transmission failure gives exactly one generation request and `AMBIGUOUS`;
     - HTTP errors 400, 429, 500 and 529 each give exactly one request and `HTTP_ERROR`;
     - the attempt logs precede every retry.
10. **No overrides.** No flag, environment variable or argument can clear either lock, or change the pin, the headroom factor or `max_retries`. The A3 rejection tests are extended to cover these.
11. **Hashes.** The implementer recomputes and reports the three Part 1 hashes and the body length.
12. **Assumption A2 confirmed or refuted.** A2 (`max_tokens` bounds thinking tokens) is confirmed against the provider's public documentation and cited by URL and read date. If it cannot be confirmed, stop.
13. **Bytecode and interpreter control (B-03).**
    - `test_m3_env_check.py` passes in CI on all three Python versions, including its subprocess test.
    - On the implementer's machine, both `python -E -s -S -X "pycache_prefix=<new empty folder>" -m proposer.m3_env_check` and `... -m proposer.m2_harness --help` exit 0.
    - The Stage 1 record includes a planted-bytecode demonstration in a temporary copy of the repository. A stale `.pyc` placed in a `__pycache__` folder is loaded under plain `python`, and is not loaded under `-X pycache_prefix=<empty folder>`. A sourceless `.pyc` is rejected by `m3_env_check`.
14. **Committed-state independence (B-04).** With `test_m3_committed_state.py` set aside, the suite passes for each of these committed lock states, applied in a temporary copy: Gate A (False, True), Gate C (False, False), closure (True, True). This proves that only the committed-state file depends on the committed locks.
15. **Register.** Byte-identical prefix to `a1bcb8d`, LF only, trailing newline.
16. **CI.** Green on 3.10, 3.11 and 3.12.

### A.4 AUTH-021 closure (appended in the same PR, in the AUTH-020 closure format)

```
### AUTH-021 closure

Status: AUTH-021 SPENT AND CLOSED. Merged as a1bcb8d (PR #28, merge commit, [FILL] UTC, per GitHub).
PR: head [FILL]; PR CI run [FILL] concluded success on Python 3.10, 3.11 and 3.12 (per GitHub, read [FILL]).
Suite: the implementer ran the full suite on main at a1bcb8d: [FILL] tests OK; the main CI run on a1bcb8d
concluded success on Python 3.10, 3.11 and 3.12 (run [FILL], per GitHub, read [FILL]).
Recorded: [FILL] (machine clock).

AUTH-021 has been exercised in full and holds no remaining authority. This record authorizes nothing further.
It supersedes the entry's earlier status line without editing that line.
```

Evidence requirements:
- Every value comes either from GitHub (`gh pr view 28`, `gh run view <id>`) or from a local suite run on a clean checkout of `a1bcb8d`.
- The Stage 1 record gives the command and read date for each value.
- A value that cannot be read is reported, not estimated, and stops Stage 1.

### A.5 Stop conditions (Stage 1 halts and reports)

- `origin/main` is not at `a1bcb8d` (A.0).
- Any Part 1 hash or the body length differs.
- Any M2-equivalence test or cited retry test needs editing to pass.
- Any existing test needs an edit other than T-1 to T-5.
- The planted-bytecode demonstration (A.3.13) does not behave as stated.
- The generation lock cannot be placed ahead of every other action in `run()`.
- The headroom check cannot be placed between the recount and the reservation without touching a protected file.
- The transport does not receive `bundle.generation_bytes` unchanged.
- A2 cannot be confirmed.
- A test would need the real evidence folder, the evaluation key, any M2 evidence or a real API key.
- An AUTH-021 closure value cannot be read.
- Any change is needed outside A.1.

### A.6 Gate A does not authorize

- creating the evidence folder;
- any dry run, token count or generation call;
- clearing the generation lock;
- opening or searching the evaluation key.

---

## Part 4 — Gate B: one free dry run

### B.1 Preconditions (each checked and recorded by the operator before Gate B is signed)

1. Gate A is merged, and `main` CI is green at the merge commit.
2. `git rev-parse HEAD` equals the Gate A merge commit, and `git status --porcelain --untracked-files=no` is empty.
3. The request-body hash, recomputed on this checkout, equals the Part 1 value. The command is supplied in the Gate A Stage 1 record.
4. `C:\Users\User\WorldCraft-Evidence\imp-001-m3` does not yet exist.
5. **Environment check E1–E4 passes (AC-04, B-03).** It is run in the PowerShell session that will run the dry run, from the repository root.
   - **E1, untracked and ignored files.** `git status --porcelain --ignored` lists only:
     - `!!` entries that are `__pycache__/` directories;
     - `!! containment_matrix.json`;
     - `?? scratch_note_contract002_gap5_citation_drift.md`;
     - `?? scratch_ruling002_10.5_worksheet.md`.

     **Any `*.pyc` outside a `__pycache__` directory, and any other entry, is a stop.** Existing files are not deleted. The operator records the entry and decides under §2.8(a): a local fix with a signed note, or an amendment. Under E2, the `__pycache__` folders are bypassed rather than trusted.
   - **E2, fresh bytecode cache and source-only imports.** First choose a new, empty cache folder for this gate and confirm that it does not exist yet:

     ```
     $pfx = "C:\Users\User\WorldCraft-Pycache\gate-b-1"
     Test-Path $pfx
     New-Item -ItemType Directory $pfx
     python -E -s -S -X "pycache_prefix=$pfx" -m proposer.m3_env_check
     ```

     - `Test-Path` must print `False` before the folder is created.
     - `m3_env_check` must exit 0. Its report must show:
       - Python 3.10 or later;
       - the expected interpreter path;
       - every non-standard-library module loaded from a `.py` file inside `C:\Users\User\WorldCraft-Visuals\`;
       - every `__cached__` path under `$pfx`;
       - no sourceless module.
     - The report is saved, unedited, as `AUTH-022_GateB_envcheck_<n>.json` outside the evidence folder.
     - A repeat (§2.8(a)) uses a new folder: `gate-b-2`, `gate-b-3`.
   - **E3, Python environment variables.** `Get-ChildItem env:PYTHON*` is recorded. Python ignores these variables under `-E`; the record documents what was present.
   - **E4, startup customization.** `-S` disables `site`, so `sitecustomize`, `usercustomize`, `.pth` files and user site-packages are not loaded. E2 confirms the flags and that none of these modules was loaded.

### B.2 Acts authorized

1. The operator creates `C:\Users\User\WorldCraft-Evidence\imp-001-m3` as an empty, ordinary folder (not a link or junction).
2. The operator sets `ANTHROPIC_API_KEY` in the PowerShell session only. The key is never pasted into any chat, file or record.
3. In the same session, and with the same `$pfx` used for E2, the operator runs:

   `python -E -s -S -X "pycache_prefix=$pfx" -m proposer.m2_harness dry-run --milestone m3`

   Repeats are allowed only under §2.8(a). E1–E4 are re-run, with a new prefix folder, before each repeat.

### B.3 Acceptance (every item must hold; each is recorded in the Gate B record)

- Exit code 0. `status = COMPLETE` and `generation_request_sent = false`.
- `git.commit` equals the Gate A merge commit, and `tracked_tree_dirty = false`.
- `packet_sha256_matches_expected = true`.
- `request_body_sha256_matches_expected = true`, and `request_body_sha256` equals the Part 1 value.
- `rates_verified_on = 2026-12-06`, `model = claude-opus-5-5`, `max_tokens = 64000`.
- `cost_report.within_cap = true` and `input_headroom.passed = true`.
- The folder holds only `M3_DRYRUN_*.json` files, and the accepted one is named.

### B.4 Gate B record

A signed operator file outside the folder: `C:\Users\User\WorldCraft-Evidence\AUTH-022_GateB_record.md`. It contains:
- the Gate A merge commit and the protocol file's SHA-256;
- the E1–E4 results and the prefix folder used;
- **the name, size and SHA-256 of every file in the folder** (every dry-run report, accepted or not);
- the name and SHA-256 of every Gate B stop record;
- the name and SHA-256 of every E2 report;
- which report was accepted;
- the B.3 values.

### B.5 Gate B attestation (B-02)

Once the Gate B record is final, the operator hashes it and writes a separate signed attestation: `C:\Users\User\WorldCraft-Evidence\AUTH-022_GateB_attestation.md`. The attestation states the Gate B record's file name, size and SHA-256. The attestation's own hash is computed and carried into Gate C. Neither record contains its own hash.

---

## Part 5 — Gate C: clear the generation lock, then the single paid attempt

### C.0 Gate B evidence re-verification before Gate C is authorized (R2 first check, B-02)

Before the operator signs the Gate C authorization (C.0a), he re-hashes the Gate B material and compares each item against its reference:

| Re-hashed | Reference |
|---|---|
| the Gate B record | the hash stated in the Gate B attestation (B.5) |
| every file in the evidence folder | the Gate B record |
| every Gate B stop record and every E2 report | the Gate B record |

The folder must contain no file that the Gate B record does not list. A mismatch is a stop: the operator writes a custody-breach record, and Gate C is not authorized.

### C.0a Gate C authorization (B-01)

A signed operator record outside the folder: `C:\Users\User\WorldCraft-Evidence\AUTH-022_GateC_authorization.md`. It is signed after C.0 passes and **before** Claude Code starts the Gate C PR. It contains:
- the C.0 result;
- the Gate A merge commit and the protocol file's SHA-256;
- the hashes of the Gate B record and the Gate B attestation.

It authorizes two things:
- the Gate C PR (C.1);
- **conditionally**, the single invocation in C.3. That invocation may happen only after the PR is merged and every C.2 precondition is met and recorded in the Gate C execution record (C.2.8).

Its hash is computed and goes into the PR's register append.

### C.1 Gate C PR

**C.1.1 Scope.** Exactly three files:
- `proposer/m2_config.py`: M3's `generation_locked=True` becomes `False`, with a comment citing AUTH-022 Gate C. Nothing else changes.
- `proposer/tests/test_m3_committed_state.py`: `test_m3_committed_lock_state` is replaced with the text fixed in C.1.2. Nothing else changes.
- `docs/authorizations.md`: an append containing:
  - the SHA-256 of the Gate C authorization;
  - the C.0 result;
  - the SHA-256 of the Gate B record and of the Gate B attestation;
  - the name, size and SHA-256 of every evidence-folder file (with the accepted report marked), of every Gate B stop record, and of every E2 report;
  - the **run-command template**: `python -E -s -S -X "pycache_prefix=<fresh empty folder>" -m proposer.m2_harness run --milestone m3 --authorization-ref "AUTH-022 Gate C <SHA-256 of the Gate C execution record>"`.

  The template's placeholder is filled only when the command is run (C.3). The register never needs the execution record's hash in advance.

**C.1.2 Fixed replacement for `test_m3_committed_lock_state`.** It asserts:
- (i) `execution_locked is False`, `generation_locked is False`, `max_retries == 2` and `rates.verified_on == "2026-12-06"`;
- (ii) `run()` on the committed M3 config **without** an API key passes both locks and stops at the API-key check, with zero connections and zero files;
- (iii) the same dry-run assertion as in Gate A, unchanged;
- (iv) through the CLI, with no API key, both `run --authorization-ref T --milestone m3` and `dry-run --milestone m3` exit 2 with the "no API key" message.

Every other test stays unedited and keeps passing. A.3.14 already proved this for the Gate C lock state.

**C.1.3 Stages, approvals and network permissions** (the A.2 table, applied to this PR):
- **Stage 1:** local, branch `auth-022-gate-c`, no commit. `git fetch` and read-only `gh` only.
- **Stage 2:** begins **only after the operator explicitly approves the Stage 1 report in writing**. `git push` and PR creation.
- **Merge:** the operator only.
- No Anthropic endpoint in any stage. `ANTHROPIC_API_KEY` is neither set nor used.

**C.1.4 Implementer restrictions.**
- **Claude Code does not run `m3_env_check`, `dry-run` or `run`.**
- It does not create, read or list the evidence folder or any operator record. The operator supplies the register values as text.

**C.1.5 Acceptance.**
- `git diff --stat` against the Gate A merge commit shows exactly the three files.
- The operator reviews the **full diff** of all three files, not only the stat.
- The register prefix is byte-identical.
- The full suite and CI are green on Python 3.10, 3.11 and 3.12.
- The negative control "`generation_locked` left `True`" fails C.1.2.

**C.1.6 Stop conditions.**
- Any change is needed outside the three files.
- Any Gate A test fails.
- The register prefix differs.
- `origin/main` has moved past the Gate A merge commit in a way that touches anything other than this PR's files.

### C.2 Preconditions (checked and recorded by the operator immediately before the run, in one sitting)

1. The local checkout is at the Gate C merge commit, and the tracked tree is clean.
2. **Gate B evidence re-verified a second time (R2 second check, B-02).** The operator re-hashes every file in the evidence folder, the Gate B record, the Gate B attestation, every Gate B stop record and every E2 report. Each must equal the value in the merged Gate C register append, with no extra or missing file. A mismatch is a stop: the operator writes a custody-breach record and does not run.
3. E1–E4 (§B.1.5) are re-run in the session that will run the attempt, using a new, empty prefix folder (`C:\Users\User\WorldCraft-Pycache\gate-c-1`). The E2 report is saved as `AUTH-022_GateC_envcheck_<n>.json`.
4. The request-body hash, recomputed on this checkout, equals the Part 1 value.
5. Pricing is re-read on the provider's pricing page **on the same calendar day as the run**. Opus 5.5 must still be $4 / $20 per MTok, with no applicable modifier from Part 6. Any change is a stop. Rates change only through a new reviewed PR.
6. The evaluation key's reference copy is re-hashed and equals the AUTH-021 value. The result is recorded.
7. The prepaid backstop is in place: Console auto-reload is off, and the available credit is no more than $5.
8. **Gate C execution record (B-01).** A signed operator record outside the folder: `C:\Users\User\WorldCraft-Evidence\AUTH-022_GateC_execution_record.md`. It records:
   - the results of items 1–7;
   - the E2 report's hash and the prefix folder;
   - the Gate A and Gate C merge commits;
   - the protocol file's SHA-256;
   - the Gate C authorization's SHA-256.

   It is finalized and then hashed. It does not contain its own hash. A further invocation after a pre-reservation stop (§2.8(b)) needs a new execution record.

### C.3 Act authorized: exactly one invocation, run by the operator

In the same session and with the same `$pfx` as C.2.3:

`python -E -s -S -X "pycache_prefix=$pfx" -m proposer.m2_harness run --milestone m3 --authorization-ref "AUTH-022 Gate C <SHA-256 of the Gate C execution record>"`

At run time the harness recounts input tokens. Before anything is reserved, it enforces both the $2.00 guard and the 25% headroom check against that recount.

### C.4 Outcomes

Every outcome is handled under §2.8(b)–(d). Nothing is deleted, edited, re-run or excluded.

### C.5 Sealing

Per §2.8(e), after any run that created a reservation.

### C.6 Closure PR (described here; it needs its own authorization)

The next register PR after the run, authorized separately, does three things:
- records the closure of AUTH-022, including the manifest's SHA-256 (§2.8(e));
- **restores both M3 locks** to `execution_locked=True` and `generation_locked=True`;
- replaces `test_m3_committed_lock_state` with a closure version that asserts:
  - (i) both locks `True` and `max_retries == 2`;
  - (ii) `run()` stops on the generation lock, with zero connections and zero files;
  - (iii) `dry_run()` stops on the execution lock, with zero connections and zero files;
  - (iv) through the CLI, with no API key, both commands exit 2 with a message naming a lock.

  Every other test stays unedited. A.3.14 already proved this for the closure lock state.

The reservation is never touched. Restoring the locks is defense in depth and does not replace reservation enforcement.

**Lock lifecycle:**

| Point | `execution_locked` | `generation_locked` |
|---|---|---|
| Before Gate A (AUTH-021) | True | — (field does not exist) |
| After Gate A, through Gate B | False | True |
| After the Gate C PR | False | False |
| After the closure PR | True | True |

---

## Part 6 — Spend bound, uncertainty and pricing modifiers

**Enforced in code at run time, before reservation, against the run's own recount of input tokens:**
- **Existing guard:** `counted_input × $4/MTok + 64,000 × $20/MTok ≤ $2.00`. Output alone bounds at **$1.28**.
- **New headroom check:** `1.25 × counted_input × $4/MTok + $1.28 ≤ $2.00`, i.e. counted input ≤ 144,000.
- Both checks fail closed.
- $2.00 is an estimated ceiling, not billed cost. Billed cost is recorded separately (M2 §5).

**Expected input.** The request body is 51,187 bytes. A rough estimate is 12,000–17,000 input tokens, about $0.05–$0.07. This estimate is for review only; the dry run is the measurement.

**Modifiers checked against the request as built:**

| Modifier | Applies? | Basis |
|---|---|---|
| Long-context surcharge | No | none published for Opus 5.5 (verified 2026-12-06) |
| Prompt caching (write premium) | No | no `cache_control` in the body |
| Batch API | No | Messages endpoint, streaming |
| Fast / priority mode | No | no such parameter in the body |
| Data residency / regional inference | No | no geography parameter; default routing |
| Tool-use system tokens | No | no tools in the body |
| Thinking tokens | Billed as output | bounded by `max_tokens` (A2, confirmed in Gate A) |

---

## Part 7 — Decisions

| # | Status |
|---|---|
| D1 | **Agreed.** Two locks: Gate A enables the dry run; the Gate C PR enables generation; the closure restores both. |
| D2 | **Decided by the operator 2026-12-07: Option 1.** At most 2 retries, only after proven non-transmission. This is a declared exception to "disabled automatic retries". A.3.9 specifies the reviewers' condition, and the condition is satisfied when those tests pass in Gate A. |
| D3 | **Agreed.** Request-body pin, plus a transport-bytes test (A.3.6). |
| D4 | **Agreed as amended.** 25% headroom, enforced in code against Gate C's own recount. |
| D5 | **Agreed.** "No evaluable output" is a run status, not a class. |
| D6 | **Agreed as amended** (§2.3). |
| D7 | **Decided by the operator 2026-12-07: none.** The operator checked the files and found that none of them holds the authored Pell × Tamsin design. Disclosure: on 2026-12-07 Claude saw a `git grep` excerpt the operator pasted. It showed the `README.md` dev-character roster line, and the Pell Dunmore and Tamsin Vey rows of `dev_data/prop001/CORRESPONDENCE.md`. Those rows are profile fields: properties, conditions, flags, limitations, visual traits, `derives_from`, proper nouns and exclusion candidates. All of that is packet content. Claude has opened no other file on the D7 list. |
| D8 | **Decided by the operator 2026-12-07: Option B.** A defensible proposal is class 1 or 2. CREATIVE "no" is an annotation and never changes the class (§2.3). |

## Part 8 — Assumptions remaining

- **A1.** Opus 5.5 standard pricing is $4 / $20 per MTok, with no long-context surcharge. Claude and ChatGPT each checked this on 2026-12-06. It is re-checked on the run day (C.2.5).
- **A2.** `max_tokens` bounds all output tokens, thinking included. To be confirmed in Gate A (A.3.12); Gate A stops if it cannot be confirmed.
- **A3 (reworded, AC-09).** The count-tokens result is an estimate and is not guaranteed to equal billed input. The coded 25% headroom check reduces the risk of exceeding the estimated spending ceiling, but does not guarantee that every possible discrepancy is covered. Actual billed cost is recorded separately.
- **A4.** Claude does not know the prepaid balance or the auto-reload state. C.2.7 checks both.
- **A5.** No past chat or Project document visible to Claude contains evaluation-key content. This rests on the AUTH-021 (c) statement, to the operator's knowledge. The blind review's isolation (§2.6.1) reduces reliance on it.
- **A6.** The packet and request-body bytes are the same on Windows and Linux checkouts. M2's packet pin matched on Windows. B.1.3 and C.2.4 confirm this.
- **A7.** No interim change to REQ-001, the schema or the validator contract. Any such change would break the pin and stop the run.
- **A8 (new, AC-02).** `http.client` sends the `body` bytes it receives unchanged. Tests prove which bytes reach `conn.request`; socket-level bytes are not tested.
- **A9 (AC-04, B-03).** `-E -s -S -X pycache_prefix=<fresh empty folder>`, together with E1–E4 and `m3_env_check`, is sufficient interpreter isolation for a standard-library-only harness. Claude tested this offline on 2026-12-07 on Python 3.13:
  - a stale `.pyc` planted in `__pycache__` was loaded under plain `python3` but not under `-X pycache_prefix=<empty folder>`;
  - a sourceless `.pyc` was still importable, which is why E1 and `m3_env_check` reject sourceless modules.

  Gate A repeats this (A.3.13) and CI tests it on 3.10 to 3.12. B.1.5 and C.2.3 apply it on the operator's machine.
- **A11 (new).** The E2 check and the harness run, executed one after the other in the same session with the same fresh prefix folder, see the same compiled bytecode. Nothing writes into the prefix folder between them except Python itself.
- **A10 (new, AC-06).** claude.ai incognito chats run without memory or past-chat retrieval. If that turns out not to hold, the substitute in §2.6.1 applies and is disclosed.

## Part 9 — Deviations from existing protocols and earlier statements

1. **Rates.** A separate M3-only rates object, not an update to the verified date on the shared rates. M2's values are unchanged.
2. **Lock model.** AUTH-021 R4 has one lock. M3 now has two, plus a defined closure state. Each lift is a reviewed code change, as R4 requires.
3. **Two execution PRs** (Gate A and Gate C), with the closure PR authorized separately.
4. **Retries.** M2 protocol §6 allowed a retry after an HTTP error; the harness and this protocol never do. D2 Option 1 is a declared exception to "disabled automatic retries".
5. **Headroom** is a new M3-only guard in the harness. M2's guard is unchanged.
6. **Outcome classes.** The wording is unchanged. §2.3 adds assignment rules, under which class 3 is applied as "valid but not defensible". It also adds final classification authority and a separate run status.
7. **Invented Bridge.** The AUTH-021 clause is word for word. §2.4 adds a hold on the reveal and a signed ruling.
8. **Interpreter invocation.** The documented command `python -m proposer.m2_harness …` becomes `python -E -s -S -X "pycache_prefix=<fresh empty folder>" -m proposer.m2_harness …` for M3.
9. **Sealing** is described as procedural and tamper-evident, not immutable.
10. **Existing AUTH-021 tests.** Five assertions or tests in `test_m3_milestone.py` that pinned the committed M3 lock state are edited or moved under T-1 to T-5. AUTH-021 required those tests; their coverage moves into `test_m3_committed_state.py`, and none of AUTH-021's M2-equivalence tests changes.
11. **Gate C records.** The single v3 "Gate C act" is split into a Gate C authorization, signed before the PR, and a Gate C execution record, signed immediately before the run.
12. **New module.** `proposer/m3_env_check.py` is a new standard-library module. The harness does not import it.

## Part 10 — Changes from v2, with traceability

| Source | Finding | v3 change | Where |
|---|---|---|---|
| ChatGPT AC-01 | Wrong precondition reference | Already resolved in v2. The reference was renumbered to C.2.7 in v3. | Part 1 |
| ChatGPT AC-02 | Exact transmitted bytes | Test on the body that `FakeConnection.request` received (hash + length). The implementer confirms that the provider passes the body through unchanged; stop if not. Assumption A8 added. Protocol and implementation identified by hash and commit. | A.3.6, A.5, A8, Part 1 |
| ChatGPT AC-03 | Network permissions by stage | Stage table: Stage 1 has no push or PR; Stage 2 allows push and PR creation; merge is operator-only; no API endpoint at any stage; read-only access to public provider documentation for A2. | A.2, C.1.3 |
| ChatGPT AC-04 | Untracked or ignored files, environment | `-E -s -S` invocation and environment check E1–E4 at Gates B and C. No deletion of existing files. | Part 1, B.1.5, B.2.3, C.2.3, C.3, A.3.13, A9 |
| ChatGPT AC-05 | Response-model mismatch | Mismatch: no retry, no change to evidence or VALID, attribution claim suspended until a signed resolution. | §2.5 |
| ChatGPT AC-06 | Reviewer isolation, custody wording | Incognito chat outside the Project, a disclosed substitute, disclosed limits; the reveal defined as the single narrow custody exception. | §2.6.1, §2.6.8, A10 |
| ChatGPT AC-07 | Windows read-only is not immutability | Seal described as procedural and tamper-evident; second-location copy; manifest hash in the register. | §2.8(e), C.6 |
| ChatGPT AC-08 | Restore both locks | The closure PR restores both locks, with a predeclared closure test text and lifecycle table. The reservation is untouched. | C.6 |
| ChatGPT AC-09 | Token-count wording | A3 reworded as specified. | Part 8 |
| ChatGPT R2 | Gate B re-verification before authorization and before execution | C.0 (before signing the act and the PR append) and C.2.2 (immediately before the run). All files hashed, not just names. | C.0, C.2.2, B.4 |
| ChatGPT R4 | Stage 1 approval before Stage 2 | Written operator approval of the Stage 1 report is required before Stage 2, in Gate A and Gate C. | A.2, C.1.3 |
| ChatGPT R5 | Signed Invented Bridge ruling | The ruling must be recorded, signed and hashed before anything that depends on it proceeds. | §2.4 |
| ChatGPT D2 condition | Retry-boundary tests | 13 existing tests cited by name, plus new M3 equivalents and negative controls on `max_retries`. | A.3.8, A.3.9 |
| Operator | D2 = Option 1 | Adopted. | §2.7, Part 1, Part 7 |
| Operator | D7 = none | Recorded, with Claude's exposure disclosure. | Part 7 |
| Operator | D8 = Option B | Adopted. Class 3 applied as "valid but not defensible". | §2.3, Part 7 |
| Claude | Claude Code's checkout was stale (`origin/main` at `9d97dbe`) | A.0 starting-point check. | A.0, A.5 |
| Claude | Lock state before Gate A | Lifecycle table. | C.6 |

## Part 11 — Changes from v3, with traceability

| Source | Finding | v4 change | Where |
|---|---|---|---|
| ChatGPT B-01 | The Gate C act and the PR depend on each other (circular) | Split into a **Gate C authorization**, signed before the PR, whose hash goes in the register; and a **Gate C execution record**, signed after the merge and the C.2 checks, whose hash goes in `--authorization-ref`. The register holds a run-command template. No new gate, and no new execution PR. | header, C.0a, C.1.1, C.2.8, C.3, §2.8(b) |
| ChatGPT B-02 | Gate B verification refers to itself (circular); stop records not re-checked | Detached-signature rule. New **Gate B attestation** holding the Gate B record's hash. C.0 checks against the attestation and the Gate B record. C.2.2 checks every item, including stop records and E2 reports, against the merged register append. | Signatures rule, B.4, B.5, C.0, C.2.2 |
| ChatGPT B-03 | Cached bytecode can run unreviewed code | `-X pycache_prefix=<fresh empty folder>` at Gates B and C, so existing `__pycache__` folders are bypassed. E1 rejects any `.pyc` outside `__pycache__`. New `proposer/m3_env_check.py` checks source-only imports, cached paths under the prefix, and the flags. Unit tests, a subprocess test in CI, and a planted-bytecode demonstration in Gate A. Claude reproduced the risk and the fix offline (A9). | Part 1, A.1.4, A.1.5, A.3.8, A.3.13, B.1.5, B.2.3, C.2.3, C.3, A9, A11 |
| ChatGPT B-04 | Behavior tests inherit the execution lock | Every behavior test sets both locks explicitly. A.3.14 proves only `test_m3_committed_state.py` depends on the committed lock state, at Gate A, Gate C and closure states. | A.1.5, A.3.3–A.3.9, A.3.14 |
| **Claude N-01 (new, blocking)** | **v3 said existing test files would be unedited. Five AUTH-021 tests in `test_m3_milestone.py` assert the committed M3 lock state or the M2-equal rates, and would fail under Gate A.** Found by reading the file at `a1bcb8d`: `test_values`, `test_the_committed_m3_configuration_stops_before_looking_at_its_root`, `test_milestone_m3_exits_2_on_the_lock_even_without_a_key`, the last line of `test_no_option_or_environment_variable_reaches_the_configuration`, and `M3TestCase.setUp`. Neither review of v3 caught it. | Predeclared edits T-1 to T-5. The committed-state test gains a CLI assertion (iv) at all three stages. | A.1.5, A.3.2, A.5, C.1.2, C.6, Part 9.10 |
| ChatGPT optional | `repo_commit_sha` identity | The run record identifies the Gate C checkout. | Part 1 |
| ChatGPT optional | Wording of the §2.4 hold | The hold applies while a judgment is unresolved. The marked record is preserved. | §2.4 |
| ChatGPT optional | stderr may be unavailable | Record that it was unavailable. | §2.8(d) |
| ChatGPT optional | Full diff review | Required in C.1.5. | C.1.5 |
| ChatGPT optional | Wording of the D2 condition | Specified by A.3.9; satisfied when those tests pass. | Part 7 |
| Claude optional | §2.8(a) was stricter than needed | Local fixes allowed with a signed note. Anything else still needs an amendment. | §2.8(a), §2.8(b) |
| Claude optional | "In CI if practical" | Replaced by a required CI test (A.3.13). | A.3.13 |

---

### Operator statement (verbatim)

> I, Kevin Brown, issue AUTH-022 from Draft v4 (SHA-256 1f6c530c9a46393045a3061634d20a33cdf808a4015299b902105949ccda1af1, 65,517 bytes) and sign Gate A only. Gate A authorizes Stage 1 local implementation as specified in Part 3. Stage 2 requires my separate written approval of the Stage 1 report; merge is my act. Gates B and C are not authorized. Decisions recorded: D2 Option 1, D7 none, D8 Option B. Granted at: 2026-12-07 13:32 America/New_York

The entry text above is Draft v4 as approved, copied byte for byte from the draft file except that the single `[FILL at signature]` placeholder in the header block is filled with the time in the operator's statement.

---

### Implementation and verification record (Stage 1, local; written before any commit)

Recorded 2026-12-07 23:12 -0500 (machine clock). This is the AUTH-022 Gate A Stage 1 record. Nothing is committed, pushed or opened. The PR URL,
head SHA and CI results exist only after Stage 2 and are reported to the operator in chat, not committed back to the branch.

- **Unsigned draft.** `AUTH-022_draft_v4.md`, 65,517 bytes, SHA-256 `1f6c530c9a46393045a3061634d20a33cdf808a4015299b902105949ccda1af1`, equal to
  the operator's value. It was read, not modified, and still sits unchanged in the Downloads folder. The entry above is that file's text with only the
  `Granted at` placeholder filled.
- **A.0 starting point.** `git fetch origin` (authorized) was run. `origin/main` was `a1bcb8dff83565d7ebde5360b31b1dd8c069c3d0`, equal to local `main`.
  Branch `auth-022-m3-2` was created from `origin/main` at that commit, before any edit. The tracked tree was clean; the two untracked scratch notes were left
  alone. Python on this machine is 3.12.10, the only runtime installed; 3.10 and 3.11 were not run locally.
- **Baseline.** The full suite on a clean `git archive` of `a1bcb8d`, outside the repository: 732 tests OK. The final working tree: 773 tests OK
  (732, minus the two removed under T-3 and T-4, plus 43 new: 26 appended to `test_m3_milestone.py`, 1 in `test_m3_committed_state.py`, 16 in `test_m3_env_check.py`).

#### Files (the register is excluded: its hash cannot be stated inside it and is in the operator report)

| File | Bytes | SHA-256 |
|---|---|---|
| `docs/imp_001_m3_measurement_protocol.md` (new) | 15,228 | `a43d05705a73ba1dc9fcd8579b113ee3a3112ecf5898cf6015e610806c5e28b4` |
| `proposer/m2_config.py` | 8,980 | `7c79fa9d4a784572f4961f06ae636163b2033eee3570b92f9b2a4e302b5bc224` |
| `proposer/m2_harness.py` | 23,078 | `e929671729b43207f53ae984815a11cc205ff97cbe8e9a701c7e6a6f4df50394` |
| `proposer/m3_env_check.py` (new) | 5,875 | `d0d730c1336131cb8dcce45f6bead9dc970e4ce360719956e0f050c7144b8dcd` |
| `proposer/tests/test_m3_milestone.py` | 48,910 | `0c5d152dba719827eb4ca907bb8442c3e9c2d046fb959095ab8e633c855ee643` |
| `proposer/tests/test_m3_committed_state.py` (new) | 3,201 | `e0bafbff311c357baea6b1ca30e036f251faad0fe484ec984691744e8aab770c` |
| `proposer/tests/test_m3_env_check.py` (new) | 7,137 | `da216147154afafbf640a1c319cfd0487302b344d0856fa93903233906fccf63` |

The protocol file is lines 94 to 273 of the draft, byte for byte (checked by script). The protected files (`m2_validate.py`, `m2_request.py`,
`m2_provider.py`, `m2_evidence.py`, `packet.py`, `proposer/inputs/`, `dev_data/`, `docs/imp_001_m2_measurement_protocol.md`, `fusion_synthesis/`,
`fusion_engine/`, `fusion_viewer/`, `server.py`, `dashboard.html`) show an empty `git diff` against `a1bcb8d`.

#### Evidence for A.3, numbered to match

1. **M2 equivalence.** Every AUTH-021 M2-equivalence test passes unedited. The only edits to existing tests are T-1 to T-5. `COMMITTED_RATES` is untouched
   (`verified_on = 2026-11-15`). `test_the_m2_dry_run_report_gains_no_keys` and `test_m2_records_gain_no_keys` (existing) and
   `test_m2_dry_runs_and_reservations_gain_no_new_keys` (new) show that M2 dry-run reports, reservations and run records gain no `input_headroom` key and no
   `request_body_sha256_matches_expected` key.
2. **Committed-state test.** `test_m3_committed_state.py` holds one function, `test_m3_committed_lock_state`, asserting (i) to (iv) as written. It patches
   `verify_root` and `_store` and asserts they are never called, so it cannot touch the real evidence root. The CLI messages are "generation-locked" for `run`
   and "no API key" for `dry-run`, both exit 2, with `ANTHROPIC_API_KEY` removed from the process environment for the call.
3. **Generation lock.** `GenerationLockTests.test_run_stops_on_the_generation_lock_before_anything_else` (with and without a key; `verify_root` and `_prepare` never
   called; zero connections and files) and `test_the_generation_lock_is_reported_ahead_of_the_execution_lock`. The lock is `run()`'s first statement
   (`proposer/m2_harness.py:207`).
4. **Dry run unaffected.** `DryRunUnderTheGenerationLock.test_the_dry_run_report_carries_the_m3_pins_and_headroom`: one `M3_DRYRUN_*.json` with
   `cost_report.rates_verified_on = 2026-12-06`, `packet_sha256_matches_expected`, `request_body_sha256_matches_expected` and `input_headroom.passed` all true.
5. **Request-body pin.** `RequestBodyPin.test_a_one_byte_different_body_stops_before_the_token_count` (a body one token ceiling different, and a pin differing in
   its last digit): `HarnessStop`, zero connections, no file. The check is at `proposer/m2_harness.py:225`, before the count.
6. **Transport bytes.** `TransportBytes.test_the_bytes_handed_to_the_transport_are_the_pinned_bytes`: the single generation request's `body` as recorded by
   `FakeConnection.request` hashes to the pin and is 51,187 bytes; the count request body equals `bundle.count_bytes`; the reservation's `request_body_sha256` and
   `M3_REQUEST_BODY.json` both equal the pin. **Reading of `transmit()` at this tree:** `run()` passes `bundle.generation_bytes` to `send_generation`
   (`proposer/m2_harness.py:276`); `send_generation(cfg, body, ...)` passes `body` to `transmit(cfg, cfg.messages_path, body, ...)` (`proposer/m2_provider.py:230`);
   `transmit` calls `conn.request("POST", path, body=body, headers=headers)` (`proposer/m2_provider.py:177`) with no change to `body`. Claude's reading at `a1bcb8d` is confirmed. No provider change was needed or made.
7. **Headroom.** `InputHeadroom`: 144,000 passes and the reservation records `input_headroom` (factor `1.25`, counted 144000, bound equal to 2, cap `2.00`, passed true);
   144,001 raises `HarnessStop` after the count (one connection, a count request only) with no reservation and no file; 180,000 passes `cost_report`
   (`generation_permitted` true) and fails headroom with `HarnessStop`, not `SpendGuardError`. A source-order test fixes the headroom call between
   `enforce_spend_guard(report)` and `store.reserve(`.
8. **Negative controls.** Each change was made alone in a temporary copy outside the repository, by an exact-match edit that had to apply once; the unmutated
   copy passed before and after (283 tests in `proposer/tests`). Results (failing tests, class names abbreviated):

   | Change | Result | Failing tests |
   |---|---|---|
   | generation lock removed | detected | `CommittedM3LockState.test_m3_committed_lock_state`; `GenerationLockTests.test_run_stops_on_the_generation_lock_before_anything_else`; `GenerationLockTests.test_the_generation_lock_is_reported_ahead_of_the_execution_lock` |
   | lock moved after the key check | detected | the same three |
   | lock applied to `dry_run()` | detected | `CommittedM3LockState.test_m3_committed_lock_state`; `GenerationLockTests.test_dry_run_does_not_consult_the_generation_lock`; three `DryRunUnderTheGenerationLock` tests |
   | request-body check removed | detected | `RequestBodyPin.test_a_one_byte_different_body_stops_before_the_token_count` |
   | headroom check removed | detected | `InputHeadroom.test_144001_tokens_stops_after_the_count_and_before_the_reservation`; `InputHeadroom.test_180000_tokens_passes_the_existing_guard_and_fails_headroom` |
   | headroom check moved after `store.reserve` | detected | the same two |
   | M3 rates pointed at `COMMITTED_RATES` | detected | `M3Config.test_values`; `CommittedM3LockState.test_m3_committed_lock_state`; `DryRunUnderTheGenerationLock.test_the_dry_run_report_carries_the_m3_pins_and_headroom` |
   | `execution_locked` left `True` | detected | `CommittedM3LockState.test_m3_committed_lock_state` (the only one, as intended) |
   | M3 `max_retries` 0 | detected | seven, including `M3RetryBoundaries.test_the_committed_m3_retry_setting_is_two` and `M3RetryBoundaries.test_three_connect_failures_exhaust_the_retries_and_block_a_second_invocation` |
   | M3 `max_retries` 3 | detected | five, including the same two |
   | `m3_env_check` accepts a sourceless module | detected | `PureChecks.test_a_sourceless_pyc_fails`; `PureChecks.test_a_sourceless_loader_on_a_py_path_fails` |
   | `m3_env_check` accepts a module outside the repository | detected | `PureChecks.test_a_module_outside_the_repository_fails` |
   | `m3_env_check` accepts a `__cached__` path outside the prefix | detected | `PureChecks.test_a_cached_path_outside_the_prefix_fails`; `PureChecks.test_a_cached_path_is_refused_when_there_is_no_prefix` |
   | behavior tests inherit `generation_locked` from the committed config | detected | 40 failures and errors across `ContractDispatch`, `InputHeadroom`, `M3RetryBoundaries`, `RequestBodyPin`, `IsolationTests`, `MalformedSuccessorOutput`, `UnknownContract` |
   | behavior tests inherit `execution_locked` from the committed config | **not detected by direct removal at the Gate A state** | the committed `execution_locked` is already `False`, so inheriting it changes nothing. A.3.8 prescribes this check as flipping each committed lock in a temporary copy: see item 14 |
   | transport body altered by one byte after hashing | detected | `TransportBytes.test_the_bytes_handed_to_the_transport_are_the_pinned_bytes`; `HappyPathTests.test_a_valid_proposal_is_recorded_completely_and_the_three_verdicts_stay_separate` |

9. **M3 retry boundaries.** The 13 cited M2-config tests (9 in `test_m2_provider.py`, 4 in `test_m2_harness.py`) pass; neither file was edited. The M3 equivalents are in
   `M3RetryBoundaries`: three connect failures give `NO_OUTPUT_PRE_TRANSMISSION_EXHAUSTED` with 1 count connection plus 3 attempts, no generation request, a reservation present, and a second
   invocation stopped by `ReservationExists` with no connection; one connect failure then success gives one generation request; six post-transmission failure modes each give one
   generation request and `AMBIGUOUS`; HTTP 400, 429, 500 and 529 each give one request and `HTTP_ERROR`; the attempt-log files for attempt n exist when the connection for attempt n+1 is made.
10. **No overrides.** `NoOverridesOfTheAuth022Settings`: thirteen candidate options are rejected by the parser on both subcommands; eight environment variables leave the resolved configuration
    identical to `COMMITTED_M3_CONFIG` with pin, factor and `max_retries` unchanged; no `run`/`dry_run` parameter name contains a lock, headroom, sha256, retries, rates or pin word; the configuration is frozen.
11. **Hashes** (recomputed offline on 2026-12-07 with the unmodified `build_packet` and `build_request`; no network): packet `d45571ca6809856905080c6c05ca06a2091285d21f719aa1fcbf3e221fa2821d`;
    system prompt `80361f93c11ac4ad3d15e16eb90fbf1e55e8e83f3d0e780d4a89c38061bb0210`; generation request body `0dc07145c4cbd2cac85c675a4c10d0227d91e5ff1a6d05be851e9fa11c68e22f`, 51,187 bytes.
    All three equal Part 1. The count-tokens body is 51,154 bytes. Command: `python -B -c "from pathlib import Path; from proposer import m2_harness as h; from proposer.m2_config import COMMITTED_M3_CONFIG as c; p,b,m=h._prepare(c,c.pair,Path('.').resolve()); print(b.packet_sha256_recomputed, b.system_prompt_sha256, b.generation_sha256, len(b.generation_bytes))"`, run from the repository root.
12. **A2 confirmed, read 2026-12-07.** `https://platform.claude.com/docs/en/build-with-claude/extended-thinking`: "Thinking tokens count toward the `max_tokens` limit for the turn" and "`max_tokens`
    remains the hard ceiling on total output". The URL `https://platform.claude.com/docs/en/build-with-claude/adaptive-thinking` served the page whose canonical address is
    `https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost`: "`max_tokens` is a hard cap on total output for the request, thinking and response text combined. Claude never
    generates past it." and, under pricing, "Tokens Claude uses while thinking (billed as output tokens)". The pages were read through a web-fetch helper agent; the quotes are as it returned them and were not re-read by the implementer directly.
13. **Bytecode and interpreter control.** On this machine `python -E -s -S -X "pycache_prefix=<new empty folder>" -m proposer.m3_env_check` exits 0 (`ok` true, no problems, 146 standard-library modules, 14 repository modules, every `__cached__` under the prefix)
    and `... -m proposer.m2_harness --help` exits 0. `test_m3_env_check.py` includes the subprocess test (CI on 3.10 to 3.12 is the confirmation for the other versions).
    **Planted-bytecode demonstration**, in a temporary copy of the repository only: a `.pyc` of `proposer/m2_config.py` was compiled into the copy's `__pycache__`, then the source was changed to say
    `HARNESS_VERSION = "imp-001-m2-harness/9.9.9"` with the same size and modification time, so the stale bytecode still looked fresh. Plain `python` imported it and printed `imp-001-m2-harness/1.0.0` (from the planted `.pyc`); with
    `-E -s -S -X pycache_prefix=<empty folder>` it printed `imp-001-m2-harness/9.9.9` (from source). Then `proposer/packet.py` in the copy was replaced by a sourceless `proposer/packet.pyc`: it imports
    under plain isolation flags (loader `SourcelessFileLoader`), and `m3_env_check` exits 1, reporting that the file is not a `.py` source file, that the loader is not a source loader and that the cached path is not under the prefix.
    The demonstration behaved as A.3.13 states.
14. **Committed-state independence.** In a temporary copy, with `test_m3_committed_state.py` set aside, the suite (772 tests) passes with the committed locks at Gate A (`False`, `True`), Gate C (`False`, `False`) and closure (`True`, `True`).
    With the file present, Gate A passes (773), and at Gate C and closure the only failure is `CommittedM3LockState.test_m3_committed_lock_state`.
15. **Register.** The append starts at the byte after the last byte of `a1bcb8d`'s register; the prefix is byte-identical, LF only, with a trailing newline (verified by script after this record was written; see the operator report).
16. **CI.** Not run: Stage 1 has no push. The suite passed locally on Python 3.12.10 only.

#### Network and scope

- Network used: `git fetch origin`; read-only GitHub metadata (`gh pr view 28`, `gh pr checks 28`, `gh run view 47606965392`, `gh run view 47608614645`, `gh run list --branch main`); read-only HTTPS reads of the two provider documentation pages above.
  No `api.anthropic.com` request of any kind was made, and no test can reach the network (each blocks sockets). `ANTHROPIC_API_KEY` was not set or used by the implementer; the inherited shell environment already held a value for it, and every test that reaches the CLI removes it from the process environment first.
- Not touched: `C:\Users\User\WorldCraft-Evidence\`, `C:\Users\User\Desktop\m2-review-pack\`, the evaluation key, M2 evidence. The two untracked scratch notes are untouched.
- Closure values (A.4) and the commands that gave them: `gh pr view 28 --json number,state,mergedAt,mergeCommit,headRefOid` (merge commit `a1bcb8d`, merged 2026-12-06T04:31:13Z, head `332669d…`), `gh run view 47606965392` and `gh run view 47608614645` (conclusions of all three Python jobs), all read 2026-12-07; the 732-test count is from the suite run on the clean archive described above.

#### Implementation choices for review

- The generation-lock stop message reads "… is generation-locked in its committed configuration …", mirroring the AUTH-021 execution-lock message.
- The `input_headroom` object has the keys `factor`, `counted_input_tokens`, `bound_usd`, `cap_usd` and `passed`. It is added to the M3 reservation and dry-run report only when `input_token_headroom_factor` is set.
- `dry_run()` records the request-body comparison and the headroom result and does not stop on either, as A.1.3 specifies; `run()` stops on both.
- New exports from `m2_config.py`: `M3_RATES` and `EXPECTED_M3_REQUEST_BODY_SHA256`. The module docstring of `m2_harness.py` and the `--milestone` help text were updated to describe the generation lock.
- `m3_env_check` also rejects a standard-library name loaded from inside the repository (a shadow), a pycache prefix inside the repository, and any load of `site`, `sitecustomize` or `usercustomize`. These go slightly beyond the A.1.4 list and are covered by tests.
- The AUTH-022 entry above keeps the draft's own top-level heading and `Part` headings unchanged, so they sit one level above the register's other `##` entries.
- Stage 1 stops here. Stage 2 needs the operator's written approval of this report.

Correction (operator-directed, before commit): Granted at corrected from 01:32 to 13:32 America/New_York; the operator mistyped the hour when signing.

---

### AUTH-022 Gate C — register append (C.1.1)

**Gate C authorization (C.0a):** `AUTH-022_GateC_authorization.md`, 10,906 bytes, SHA-256 `33a9cb93efed7bb27a66bbc36b6d6011821a4c8f80a5f1344c83eff66804b9be`. Signed by the operator 2026-12-09 14:54 America/New_York. It authorizes this PR and, conditionally, the single C.3 invocation. The record itself is kept outside the repository.

**C.0 result:** PASS. The operator performed the check on 2026-12-09, 14:47–14:48 America/New_York.
- The Gate B record matches its attestation.
- The evidence folder holds exactly the one file the Gate B record lists, with no subfolder and no link.
- Every E2 report matches the Gate B record.
- No Gate B stop record is listed.

**Gate B record:** `AUTH-022_GateB_record.md`, 2,278 bytes, SHA-256 `0fd046403965336d0acbc9c41fa9edae77f766b0aec5624c03dd197c91bd5716`.
**Gate B attestation:** `AUTH-022_GateB_attestation.md`, 271 bytes, SHA-256 `faa616697f5868bec488ad6b59756d8015da0e2633029c3382fa71f013cfbc42`.

**Evidence folder** `C:\Users\User\WorldCraft-Evidence\imp-001-m3` (every file):

| File | Bytes | SHA-256 | |
|---|---|---|---|
| `M3_DRYRUN_2026-12-08T231839284328Z.json` | 2,409 | `fad237764f6a6d9d17f21f79edbca63f11a95922fe21516fb7a02932e2c1aa10` | accepted report |

**Gate B stop records:** none.

**E2 reports:**

| File | Bytes | SHA-256 |
|---|---|---|
| `AUTH-022_GateB_envcheck_1.json` | 5,171 | `d7a7755bbb734ea244b35ad6db0c2a1bfbf9784cc8d3ae9922741887f18903d1` |
| `AUTH-022_GateB_envcheck_2.json` | 5,171 | `caa0ff0d1e65ddd9ad777c80e844311ff74f0e9a18d145c39923ffcfef257a8f` |

**Supplementary files listed in the Gate B record.** These are not stop records or E2 reports. They are recorded so that both R2 checks cover them.

| File | Bytes | SHA-256 |
|---|---|---|
| `AUTH-022_GateB_E1_note.md` (E1 precondition stop and local fix, 2026-12-08) | 1,181 | `67c8505c758f8ae4354159de213bbba06d499c033f05417a2dc28fde9055a011` |
| `AUTH-022_GateB_E1_moved_manifest.txt` | 51,350 | `c5f76ea3f13ef461ee2ca842a1b5cf2270df4234fc70e1ef383e5250f8cb3f46` |
| `AUTH-022_GateB_E1_moved_verify.txt` | 51,350 | `c5f76ea3f13ef461ee2ca842a1b5cf2270df4234fc70e1ef383e5250f8cb3f46` |
| `AUTH-022_GateB_signature.md` | 1,489 | `8d66abc88cde579a0aabd5d9e2760ed61f1c0720a4556b6df3ac8a470404b802` |

**Run-command template (C.3).** The placeholder is filled only when the command is run:

`python -E -s -S -X "pycache_prefix=<fresh empty folder>" -m proposer.m2_harness run --milestone m3 --authorization-ref "AUTH-022 Gate C <SHA-256 of the Gate C execution record>"`

This append clears the M3 generation lock (`proposer/m2_config.py`) and replaces `test_m3_committed_lock_state` (C.1.2). It authorizes nothing beyond the Gate C authorization above. The single invocation remains conditional on this PR's merge by the operator and on a signed Gate C execution record (C.2.8).

---

# AUTH-023 — AUTH-022 closure PR (C.6)

```
Authorizes:        one PR, exactly three files, that performs the AUTH-022 closure described in AUTH-022 C.6:
                   proposer/m2_config.py               COMMITTED_M3_CONFIG: execution_locked=True and
                                                       generation_locked=True; nothing else changes
                   proposer/tests/test_m3_committed_state.py
                                                       test_m3_committed_lock_state replaced with the C.6
                                                       closure version; nothing else in the file changes
                   docs/authorizations.md              this entry and the AUTH-022 closure below, appended
Does not:          authorize any provider call, token count, dry run or run; any change to the sealed
                   evidence or to any operator record; a review, reveal or classification of IMP-001 M3;
                   a retrospective parse of the M3 output; Option C; any further M3 attempt or a
                   replacement milestone; amend IMP-001 M2 or any other entry.
Stages:            Stage 1 local, no commit; Stage 2 (commit, push, open PR) only after the operator's
                   written approval of the Stage 1 report; merge by the operator only.
Granted at:        2026-12-09 16:57 America/New_York
```

### AUTH-022 closure

**Status: AUTH-022 SPENT AND CLOSED.**

**Gate C PR:** PR #30, merged as `dfe14443466367fc965a782d51c442a2af328b53` (merge commit, 2026-12-09 20:32:24 UTC). Head `339fad5b1b145ad05a126c334310951523380cb8`. PR CI run 48398034202 and `main` CI run 48398826081 concluded `success` on Python 3.10, 3.11 and 3.12.

**Gate C execution record (C.2.8):** `AUTH-022_GateC_execution_record.md`, 5,153 bytes, SHA-256 `6370f0d32c414965d61c253d82b0bd0887de70c78e726cb8f0deb9ea1c2af07b`. Signed by the operator 2026-12-09 16:10:43 -05:00. The C.3 command was run once, with `--authorization-ref "AUTH-022 Gate C 6370F0D32C414965D61C253D82B0BD0887DE70C78E726CB8F0DEB9EA1C2AF07B"` (the same hash in upper case).

**The single attempt (C.3):**
- Reservation: `03222fff469841e8ad6ea230c00e4d14`.
- Status: `COMPLETE`. `stop_reason`: `end_turn`.
- VALID: `INVALID`. Failed check: `template_structure` ("the first non-empty line must be 'OUTCOME: proposal' or 'OUTCOME: no-fusion'"). No later check was evaluated.
- Reproducibility: `REPRODUCIBLE`.
- `M3_RUN_RECORD.json` SHA-256: `d66f7ac55b80f0bf88cf9ab3047500a64610a626164621394f5fbb91ed41d3ec`.
- `M3_VERDICT.json` SHA-256: `e56bd483ae2dfe75a9822cbe0a2aecf2403f35d9bea01822c4ba42c343e8e859`.
- The milestone is consumed. `M3_RESERVATION.json` blocks M3 permanently.

**Seal (§2.8(e)):**
- Manifest: `AUTH-022_GateC_manifest.md`, 1,677 bytes, SHA-256 `7aa17097c99e4c0fd5152a5880b1db528d01f4fbbbf186034af0060a5820c52c`. It lists 13 files, all set read-only.
- Completion note: `AUTH-022_GateC_completion.md`, 1,644 bytes, SHA-256 `74f8a0eb370c190895fc724f76e8d54d203c5f249950d7ecc0204af40936f9dc`. Signed by the operator 2026-12-09 16:30:04 America/New_York.
- No second location was available (§2.8(e)(5)). The seal rests on the manifest and this register entry.

**Locks:** this PR restores `execution_locked=True` and `generation_locked=True` for M3. That is defense in depth; the reservation remains the primary block.

**Recorded elsewhere, not here:**
- billed cost: the PENDING billing addendum;
- model attribution (§2.5) and the final class (§2.3): the operator's Classification Record.

Closure does not wait on any of these. Under §2.3, class 5 follows from VALID alone.

AUTH-022 has been exercised in full and holds no remaining authority. This record authorizes nothing further. It supersedes the entry's earlier status line without editing that line.

---

# AUTH-023 closure

**Status: AUTH-023 SPENT AND CLOSED.**

PR #31, merged as `84ff6022856f7f48970e07a38fc24ca52b2fff8e` (merge commit, 2026-12-09 22:13:00 UTC, per GitHub). Head `59f2d5589617e4d1cba1659612c82451e8e5c03b`. PR CI run 48416705577 and `main` CI run 48417718199 concluded `success` on Python 3.10, 3.11 and 3.12.

This appends to the AUTH-023 entry without editing it.

---

# AUTH-024 — read-only investigation, and closure

**Status: AUTH-024 SPENT AND CLOSED.**

AUTH-024 was a read-only investigation, so it has no pull request.

| Record | SHA-256 |
|---|---|
| Signed operator authorization record | `84a7396809ab016fab4a5c596a4392d6faab688d02ca5d8257a1e446c015fdb6` |
| Retrospective index | `e6c18f7164a56bc126f410e4971dd6cf307ad9dfe43ed5af936e51642aa2a70c` |
| Closure record, signed 2026-12-23 17:13:52 America/New_York | `6245dd4520c21f4d5d4ecf7fd4eb952eb132a7748a325908ce43160a2ac4e903` |

The IMP-001 M3 verdict is unchanged: `INVALID`.

---

# AUTH-025 — Invented Bridge ruling, REQ-001 v1.1 and output contract v3

The text under "Document" is `AUTH-025_Draft_v2.md`, 17,086 bytes, SHA-256 `f571498ebed08feed10879827a20d8643af9604734aa13aff279bd77ccabb32f`, copied byte for byte. Its own status line reads as it did before signature. It was issued by the AUTH-025 Operator Authorization Record, signed by the operator 2026-12-23 17:40:30 America/New_York, SHA-256 `ec7d4503d8051107471c21613fd01da3fa3003ce6289bf3e3200623f12e072ca`. That record authorizes Stage 1. Stage 2 needs the operator's approval in chat, and the merge is the operator's.

## Document

# AUTH-025: Invented Bridge ruling, REQ-001 v1.1 and output contract v3

**Status:** DRAFT v2. NOT ISSUED. It replaces Draft v1 (SHA-256 `9c36564eac660eaa0f9fb05cfc00fe31748a9a5b28a76054d0311cc12332f8b0`). Nothing here may be carried out until Kevin Brown signs a separate AUTH-025 Operator Authorization Record that names this document's full SHA-256.
**Prepared:** 2026-12-23, by Claude (drafting and analysis only), after an independent review of Draft v1 by ChatGPT.
**Baseline:** `main` at `7ee725f1a84dc0b3866ea0bb135dd2ccab3551df`.

**In one paragraph.** Both paid runs failed on output format. M3's only defect was an 8-byte code fence line before the header (AUTH-024 Track A). M3 also showed that Test 4 of REQ-001 is stricter than the locked Fusion Engine Spec about disclosed Invented Bridges. This authorization records the operator's ruling on that question and authorizes one pull request that puts it into a new version of the proposer's instructions, tells the proposer not to use a code fence, lets a new output contract accept one, and tests all of it offline. No provider call and no paid run is authorized.

---

## Part 1. Operator ruling: Invented Bridges and Test 4

**Decision (approved by the operator 2026-12-23, Option C):**

> A disclosed Invented Bridge may resolve a potential contradiction only where the source profiles are silent or ambiguous. The bridge must state what it permits, what it does not permit, and its limits. It may not override, redefine or work around an explicit hard limitation or prohibition. Disclosing a bridge does not by itself pass any test.

**Operator's stated principle:** WorldCraft may resolve ambiguity through disclosed creative interactions, but it must never override explicit hard limitations or prohibitions.

**Sources:**
- REQ-001 v1.0, Section 2, Test 4: a potential contradiction must be resolved "from the available source properties" or the candidate rejected.
- Fusion Engine Requirements & Architecture Specification v0.1:
  - Section 13: Invented Bridges are allowed, must be specified well enough to audit, and may not silently erase limitations.
  - Section 14: a fusion may be Conditionally Compatible through a disclosed Invented Bridge.
  - Section 15, INV-12: no limitation laundering.

**Scope:**
- It is a general rule. It makes no reference to the authored Pell x Tamsin design, and the evaluation key was not used as a basis.
- It applies only to runs made with REQ-001 v1.1 or later.
- It does not reopen, re-score or reclassify M2 or M3, approve any rejected M3 candidate, trigger the key reveal, or start a reviewer addendum.
- It does not amend the Fusion Engine Specification, REQ-001 v1.0 or either measurement protocol.

**Disclosure:** the drafting session had read the locked Track B review when it recommended this wording. That review describes how the open question affected one M3 candidate. The drafting session has not seen the evaluation key's contents in this conversation. The operator knows the authored design.

---

## Part 2. What the pull request may change

Exactly these eight files:

| File | Change |
|---|---|
| `proposer/inputs/req_001_v1.1_sections_1-5.md` | New. Exact content in Part 3. |
| `proposer/packet.py` | Accept v1.0 or v1.1, whichever the caller names. No default change. |
| `proposer/m2_validate.py` | Add contract `imp-001-text-v3` (Part 4). |
| `proposer/tests/test_output_contract_v3.py` | New. Tests in Part 5. |
| `proposer/tests/test_output_contract_v2.py` | Two tests only (Part 5.3). |
| `proposer/tests/test_packet.py` | Added tests for v1.1. No existing test changes. |
| `README.md` | The Fusion Proposer results and status text only (Part 6). |
| `docs/authorizations.md` | Append-only (Part 7). |

**Must not change:** `req_001_v1.0_sections_1-5.md`, `m2_config.py`, `m2_harness.py`, `m2_request.py`, `m2_provider.py`, `m2_evidence.py`, `m3_env_check.py`, `fusion_synthesis/`, `fusion_engine/`, both measurement protocols, and every earlier register entry.

The harness is left alone on purpose. Choosing v1.1 and contract v3 for a run needs a new committed configuration, and that belongs to a separate M4 authorization.

---

## Part 3. REQ-001 v1.1 (exact content)

v1.1 is v1.0 with the three changes below and nothing else. UTF-8, LF line endings, no BOM.

| Version | Bytes | SHA-256 |
|---|---:|---|
| v1.0 (unchanged) | 10,910 | `cf3d2bad7326b1c83c64b5919ba9881f9b46d993b1662dc3e22ecf917e0f424c` |
| v1.1 (expected) | 11,937 | `7314ae658a75f315f2350591c6c2b31677121b19a68210b14e423e3f89e29ed3` |

If the built file does not match, halt.

**Change 1. Test 4.** Replace

> Either resolve it from the available source properties or reject the candidate as insufficiently supported.

with

> Either resolve it from the available source properties, resolve it with a disclosed Invented Bridge as permitted below, or reject the candidate as insufficiently supported.

**Change 2. New paragraph,** directly before the paragraph that begins "**Disclosure is not a pass.**", followed by one blank line:

> **Invented Bridges and potential contradictions.** A disclosed Invented Bridge may resolve a potential contradiction only where the source profiles are silent or ambiguous. The bridge must state what it permits, what it does not permit, and its limits. It may not override, redefine or work around an explicit hard limitation or prohibition. Disclosing a bridge does not by itself pass any test. A disclosed Invented Bridge resolves a potential contradiction only when its stated mechanism and limits establish compatibility with the applicable hard limitations and prohibitions. Merely declaring the bridge does not resolve a necessary assumption, and any remaining unresolved assumption is subject to the rejection rule below.

The last two sentences are an addition to the wording the operator approved in chat. They connect the ruling to the next paragraph, which tells the proposer to reject any candidate that depends on "an unresolved assumption". They make clear that a bridge can settle a contradiction, but that naming a bridge is not enough by itself. **Signing approves them.**

**Change 3. New paragraph,** directly after the "**Output template (format only; contains no example content)**" line and its blank line, followed by one blank line:

> The code fence below only displays the template. It is not part of the format. Do not put a code fence, or any other text, before or after your output. The first line of your output must be the `OUTCOME:` line, naming one outcome.

The fixed system prompt is not changed. It already says "with no text before or after it".

---

## Part 4. Output contract `imp-001-text-v3`

Contract v3 is contract v2 plus the rules below. `imp-001-m2` and `imp-001-text-v2` must behave exactly as they do now, and `imp-001-m2` stays the default.

1. **One outer code fence is set aside.** After line endings are normalized, if the first non-blank line begins with three backticks, the output is treated as fenced:
   - the first non-blank line must be only three backticks, an optional run of letters, and optional trailing spaces or tabs
   - the last non-blank line must be only three backticks and optional trailing spaces or tabs
   - No interior fence-like lines are permitted except for one optional, correctly paired code fence enclosing the JSON pair file within the proposal's PAIR FILE section. No-fusion reports may contain no interior fence-like lines. Any additional, misplaced, unmatched or malformed fence-like line makes the outer fence faulty and the output INVALID. Counting fence lines alone is not sufficient.
   - a "fence-like line" is any line that contains three backticks in a row. The pair file's opening fence may follow `PAIR FILE:` on the same line
   - if all three hold, those two lines are removed and every v2 check runs on what remains
   - if any fails, nothing is removed and the output is INVALID
2. **Nothing else is tolerated.** Text before the fence, text after it, a second outer fence, or a different first line inside it is still INVALID. The validator does not search for the header.
3. **It is always recorded.** Every v3 result carries an `outer_fence` check that says whether a fence was set aside, was absent, or was faulty, and why.
4. **Better failure detail.** When the header check fails under v3, the detail also gives the line number and the first 80 characters of the line found.
5. **Content checks are unchanged.** v3 relaxes no check on candidates, property ids, levels, provenance, limitations or the pair file.
6. **v3 uses the v2 grammars.** Every place that now selects v2 behavior by comparing with `CONTRACT_V2` must select it for v3 too. v3 must never fall through to the legacy candidate or levels parsing.

**Known and left alone:** for output with no outer fence, v3 behaves exactly like v2. That includes v2's existing tolerance of stray fence lines inside a report. It is recorded here for the later structured contract and is not changed by this work.

---

## Part 5. Tests

All tests are offline and use synthetic text only. No M2 or M3 output, wording or profile analysis goes into the repository.

### 5.1 Contract behavior

| Input | legacy | v2 | v3 |
|---|---|---|---|
| Plain valid no-fusion report | VALID | VALID | VALID |
| M2 layout (multiline candidates) | INVALID | VALID | VALID |
| M3 layout (whole output in a `text` fence) | INVALID | INVALID | VALID |
| Both layouts together | INVALID | INVALID | VALID |
| Plain valid proposal | VALID | VALID | VALID |
| Proposal in an outer fence | INVALID | INVALID | VALID |
| Same, with a fenced JSON pair file inside | INVALID | INVALID | VALID |
| M3 layout with CRLF line endings | INVALID | INVALID | VALID |
| Opening fence only | INVALID | INVALID | INVALID |
| Text before the fence | INVALID | INVALID | INVALID |
| Text after the fence | INVALID | INVALID | INVALID |
| Two outer fences | INVALID | INVALID | INVALID |
| Fenced report followed by a second fenced block of unrelated text, inside one outer fence or after it | INVALID | INVALID | INVALID |
| Fenced report where a required candidate field holds only fence delimiters | INVALID | INVALID | INVALID |
| Fenced proposal with a fenced block outside its PAIR FILE section | INVALID | INVALID | INVALID |
| Fenced proposal whose pair-file fence is not closed | INVALID | INVALID | INVALID |
| Other text on the opening fence line | INVALID | INVALID | INVALID |
| Other text inside the fence before the header | INVALID | INVALID | INVALID |
| Empty output, or an empty fence | INVALID | INVALID | INVALID |
| M3 layout with `stop_reason` of `max_tokens` | INVALID | INVALID | INVALID |

Also required:
- a fenced output with one real content defect (an unknown property id, a missing label, a missing limitation source) still fails that same check under v3
- a multiline-candidate report under v3 proves the v2 grammars are in use
- for unfenced text, v3 and v2 give the same verdict, failed checks and parsed fields

### 5.2 Instructions and packets

- v1.0 and v1.1 match the bytes and hashes in Part 3
- v1.1 contains the approved ruling wording word for word
- with v1.0, the packet hashes are still `de29933eff89bf0803473c305cca9d549e11728f96e4209fb6a72e3a4822b060` (M2) and `d45571ca6809856905080c6c05ca06a2091285d21f719aa1fcbf3e221fa2821d` (M3)
- with v1.1, a packet builds and records the v1.1 path
- any other requirements file is still rejected

### 5.3 The two existing tests that change

Both are in `test_output_contract_v2.py`, and both encode "exactly two contracts":
- `test_module_defines_exactly_the_two_contract_identifiers` becomes a three-identifier test
- `test_unknown_empty_and_none_contracts_raise_value_error_before_any_check` uses `imp-001-text-v4` in place of `imp-001-text-v3` as its unknown example

If any other existing test fails, halt. Do not edit it.

### 5.4 Offline replay on the two real outputs (outside the repository)

This is a one-time exception to the no-replay limits in AUTH-020 and AUTH-021, for this diagnostic only.

- Copy these two files to `C:\Users\User\WorldCraft-Scratch\AUTH-025\` and verify source and copy by hash:

| File | Bytes | SHA-256 |
|---|---:|---|
| `imp-001-m2\M2_OUTPUT_TEXT.txt` | 6,450 | `cab2653ec51312ad31d9133afacb2846804c336b2b1980bcdf64c6bbe367ad25` |
| `imp-001-m3\M3_OUTPUT_TEXT.txt` | 5,143 | `9568c482e4759c8694ba52bda2d6e17eab8976b2e6818de04d6fc094077ee978` |

- `M2_OUTPUT_TEXT.txt` is labelled STAGE-0-FORWARD, as in AUTH-024: its hash was first recorded at AUTH-024 Stage 0, not at the original run. `M3_OUTPUT_TEXT.txt` is covered by the sealed M3 manifest.
- Use the original pairs in their original order: Ilse Marrow then Sable Quillon for M2, Pell Dunmore then Tamsin Vey for M3. Take the character text from the recorded v1.0 packets, `M2_PACKET.json` and `M3_PACKET.json`, after confirming their hashes equal the two packet hashes in Part 5.2.
- Run the branch's validator on each copy under all three contracts, with `stop_reason` `end_turn` (first confirm that value in each run record, read-only).
- **Must hold, or halt:** M2 under legacy and M3 under v2 both reproduce their recorded INVALID verdicts and failed checks, and M3 under v3 is VALID.
- **Report, whatever it is:** M2 under v2 and v3. If it is INVALID, list the failed checks. That is a finding for the operator, not a reason to change the contract during this work.
- Report verdicts and check names only. Label everything "DIAGNOSTIC, NOT A VERDICT". Quote no output text.

---

## Part 6. README

Correct only what is now out of date:
- M3's output was a no-fusion report, so "neither proposal has been judged" is not accurate for M3
- M3's cause is known: a code fence line before the header
- the next step is this correction, then a separate decision on M4. The structured, machine-readable contract remains planned for when results connect to the viewer
- test counts, updated to the real numbers

It must say that both official verdicts remain INVALID, and must not describe the content or quality of either output.

---

## Part 7. Register entries (append-only)

1. **AUTH-023 SPENT AND CLOSED:** PR #31, merge commit `84ff602`, with full hash, merge time and CI results read from GitHub.
2. **AUTH-024 entry and closure:** a read-only investigation, so no pull request. Record the signed authorization (`84a7396809ab016fab4a5c596a4392d6faab688d02ca5d8257a1e446c015fdb6`), the retrospective index (`e6c18f7164a56bc126f410e4971dd6cf307ad9dfe43ed5af936e51642aa2a70c`), and the closure record (`6245dd4520c21f4d5d4ecf7fd4eb952eb132a7748a325908ce43160a2ac4e903`, signed 2026-12-23 17:13:52 America/New_York). Status SPENT AND CLOSED. State that the M3 verdict is unchanged. Do not include Track B content.
3. **AUTH-025:** this document's text, its SHA-256, the signed record's SHA-256, and the implementation record.

"AUTH-025 SPENT AND CLOSED" is owed in the next pull request that touches the register.

---

## Part 8. Stages

**Stage 1, local.** Claude Code confirms the baseline, creates branch `auth-025-bridge-ruling-contract-v3` from `7ee725f`, makes the changes, runs the full test suite and the Part 5.4 replay, and presents the full diff and results. No commit and no push.

Reading merge and CI details for PR #31 from GitHub is permitted in this stage, for Part 7.

**Review.** Claude reviews the diff against this document. ChatGPT may review as well.

**Stage 2.** After the operator approves Stage 1 in chat: commit, push, open one pull request, and report CI on Python 3.10, 3.11 and 3.12. No new signature is needed.

**Merge.** The operator merges, pinned to the reviewed head commit.

---

## Part 9. Limits

- No model-provider API requests, including token counts, dry runs or generation requests. `ANTHROPIC_API_KEY` must be absent. The real harness is not run. Existing offline tests may use synthetic or mocked transports without network access. Git and GitHub operations are permitted only as required by Parts 7 and 8, subject to their respective stage approvals. No paid experiment is authorized.
- No change to sealed evidence, signed records or the AUTH-024 retrospective folder. Reading and copying the files named in Part 5.4, and reading the two run records and two packets it refers to, is permitted.
- The evaluation key is not opened, read or hashed. The Track B review and transcript are not read.
- Both M2 and M3 stay officially INVALID, with their attempts consumed and their locks in place.
- Not authorized: M4 or any configuration for it, structured output, viewer integration, a key reveal, or an M3 Classification Record.
- Halt and report on any mismatch, any file outside Part 2, or any unexpected test failure.

---

## Part 10. Done when

1. The diff touches only the eight files in Part 2.
2. REQ-001 v1.1 matches its expected hash, and v1.0 is unchanged.
3. Every test in Part 5 passes, and the full suite passes on all three Python versions.
4. The M2 and M3 packet hashes are unchanged.
5. The replay results in Part 5.4 hold.
6. The operator has merged the pull request.

---

## AUTH-025 implementation record (Stage 1, local; written before any commit)

Recorded 2026-12-23 (America/New_York). At the time of writing nothing is committed, pushed or opened. The PR, head SHA and CI results exist only after Stage 2.

- **Starting point.** `main` and `HEAD` at `7ee725f1a84dc0b3866ea0bb135dd2ccab3551df`, tracked tree clean, `ANTHROPIC_API_KEY` absent. Branch `auth-025-bridge-ruling-contract-v3` created from it. The two untracked scratch notes were left alone.
- **Tests.** Full suite before any change: 773 OK. After: 808 OK. Proposer tests: 283 before, 318 after. Run on Python 3.12.10 only; 3.10 and 3.11 were not run locally.
- **Existing tests.** The only edits to existing tests are the two named in Part 5.3.
- **Fence rules.** In a scratch copy, 20 single-rule removals or weakenings of the v3 code were each caught by at least one test.
- **Offline replay (Part 5.4).** Run outside the repository, no provider request. DIAGNOSTIC, NOT A VERDICT. The three "must hold" conditions held. Results file `replay_results.json`, 4,837 bytes, SHA-256 `b9e3b78bba412fee49bd51b5c372d0f154695326294a4801ea7fd0762e58f166`.
- **Read beyond the Part 5.4 list.** The two run records do not hold the recorded verdicts, so `M2_VERDICT.json` and `M3_VERDICT.json` were also read, read-only, for the recorded verdict and failed-check names.

### Files (the register is excluded: its hash cannot be stated inside it)

| File | Bytes | SHA-256 |
|---|---|---|
| `README.md` | 17,482 | `42aea93efce36790f223909ca2cfa18ed8f0c776150f3ac2ca2a0d007b2bdab0` |
| `proposer/inputs/req_001_v1.1_sections_1-5.md` (new) | 11,937 | `7314ae658a75f315f2350591c6c2b31677121b19a68210b14e423e3f89e29ed3` |
| `proposer/m2_validate.py` | 24,941 | `ba52cbd57f930d2a71ac879826e73e024621919c6c5f78fff739345f2d96de49` |
| `proposer/packet.py` | 6,100 | `d120d1ab5143e76934ea9422025d215eec4efd9afe59cdb498bee404da2c50b1` |
| `proposer/tests/test_output_contract_v2.py` | 29,534 | `f94e63616bc712c14b30b110446fe9814809ae73e23c054e77878e39a6c2b42d` |
| `proposer/tests/test_output_contract_v3.py` (new) | 16,584 | `3a7fbf1c7e2351cfcaff9ee3462d1f82f7f25bcecb2259b9d25271f916843be6` |
| `proposer/tests/test_packet.py` | 18,610 | `4ee7bc10d41b46aec6efa90fe0b0de0b5de0d600d1cf57adcd6aab3f85b7bfbc` |

### Owed

"AUTH-025 SPENT AND CLOSED" is appended, append-only, in the next authorized PR that touches `docs/authorizations.md`.

---

# AUTH-025 closure

**Status: AUTH-025 SPENT AND CLOSED.**

PR #33, merged as `acae185e8acc68db4e91baaf69d990b1c59876d9` (merge commit, 2026-12-23 23:11:07 UTC, per GitHub). Head `ff371d25a36ad7c795b09ae624b95b74be3a4e53`. PR CI run 51460168273 and `main` CI run 51460764345 concluded `success` on Python 3.10, 3.11 and 3.12. The merge was run by Claude Code on the operator's command.

This appends to the AUTH-025 entry without editing it.

---

# AUTH-026 — creative instructions (REQ-001 v1.2) and the M4 comparison

The operator act for AUTH-026 is the operator's chat message below (the approval method in Part 6 of the document). It approves Stage 1 only. No paid run is authorized.

### Operator statement (verbatim)

```
I approve AUTH-026 Draft v3, SHA-256 9c6dd9d7f0b321753800cad48b9b320dd37cb5e0d4c45ca7cdd430a2087560d4, with reference diff SHA-256 c0fa639dd2ef495b0897258810c24e4f8479560779ad0f97eb7d741a7ec0a41e, for Stage 1 only. No paid runs are authorized.
```

The text under "Document" is `AUTH-026_Draft_v3.md`, 17,004 bytes, SHA-256 `9c6dd9d7f0b321753800cad48b9b320dd37cb5e0d4c45ca7cdd430a2087560d4`, copied byte for byte. Its own status line reads as it did before approval.

## Document

# AUTH-026: creative instructions (REQ-001 v1.2) and the M4 comparison

**Status:** DRAFT v3. NOT ISSUED. It replaces Draft v2 (SHA-256 `e7ba13f10bd9dc6d4da9ca440e3bbbaf71c811944dfb333ace20522df7d87294`). **No paid run is authorized by this document, even after it is approved.** Spending needs the separate approval in Part 6.
**Prepared:** 2026-12-23, by Claude (drafting, prototype and analysis only), with corrections from the operator's reviews. ChatGPT found two budget defects.
**Baseline:** `main` at `acae185e8acc68db4e91baaf69d990b1c59876d9`.

**In one paragraph.** M2 and M3 both answered "no fusion". The instructions may be part of the reason, but that is not proven. M4 tests it: the same pair, model, settings, format guide and validator, with only the creative instructions changed. Three tries use the new creative instructions and two use the current ones, under one hard $5 total. The question is whether v1.2 makes WorldCraft a better creator.

**Changed from Draft v2:** the budget check now compares input as well as output usage with the raw response (Part 4), Stage 2 requires a provider-side protection consistent with the $5 limit (Parts 4 and 6), and the matching test counts and diff hash. Everything else is unchanged, including every pinned request hash.

---

## Part 1. Operator decisions this draft carries

Approved in chat on 2026-12-23:
- Pair: **Pell Dunmore x Tamsin Vey**, in that order.
- Baseline: REQ-001 v1.1. Creative treatment: REQ-001 v1.2. Equivalent format guidance, same model settings, same validator.
- Five paid tries, each preserved independently, including unsuccessful ones.
- The M3 result is kept separate as history. It is not counted in either group.
- $5 maximum in total. Stop if the next try's maximum possible cost is more than what remains. No automatic increase.
- Creative quality and defensibility are assessed separately from mechanical validity.
- All four defensibility tests and the Option C ruling stay intact. No-fusion remains a legitimate outcome after genuine exploration.

---

## Part 2. The two instruction files

| File in `proposer/inputs/` | What it is | Bytes | SHA-256 |
|---|---|---:|---|
| `req_001_v1.1-format_sections_1-5.md` | Baseline: v1.1 plus the pair-file guide | 14,852 | `ba9ac51a870f5dff0cd110adbe34dea20e0d578baf8e7b19c0f31749edc1eb21` |
| `req_001_v1.2_sections_1-5.md` | Creative: v1.1 plus the same guide plus the changes below | 16,375 | `36efc92e1da1fec99d11540490ed6131221bf33c4af6c8eabcdedcfa171054e4` |

**The guide is identical in both files**, byte for byte (2,915 bytes). It states format rules the engine is already checked against. Some of the allowed values were never in the packet before.

**Creative changes, in v1.2 only:**
1. The task becomes "design a third: an original character", not "determine whether a fusion exists". Meaningful synthesis matters more than combining existing abilities.
2. Explore how abilities, limitations, activation conditions and costs act on each other. Develop several genuinely different ideas. Pick the strongest interaction, not the easiest to defend.
3. Rework the strongest failed idea at least once before reporting no fusion. A rework may not weaken a test, ignore a hard limitation or hide an unresolved assumption.
4. A new causal rule that can be stated is declared as an Invented Bridge. If it cannot be stated, or doubt remains, the interaction is Unresolved. Stating a rule settles no other assumption.
5. Within the limits, prefer a clearly disclosed Invented Bridge to a no-fusion report. A no-fusion report is still preferred to a fabricated connection.
6. A no-fusion report says what was reworked and why it still failed.

**Unchanged, and tested to be identical:** the whole four-tests section, including the Option C wording. Neither file names a character or hints at a mechanism.

---

## Part 3. The five tries

| Try | Instructions | Evidence folder under `WorldCraft-Evidence\imp-001-m4\` |
|---|---|---|
| 1 | Creative v1.2 | `try-1` |
| 2 | Baseline v1.1 | `try-2` |
| 3 | Creative v1.2 | `try-3` |
| 4 | Baseline v1.1 | `try-4` |
| 5 | Creative v1.2 | `try-5` |

- The order alternates so that an early budget stop does not remove only one side.
- Same for all five: `claude-opus-5-5`, 64,000 output tokens, adaptive thinking, the fixed system prompt, and output contract `imp-001-text-v3`. The requests differ only in the requirements entry. A test proves this.

| Pinned hash | Creative | Baseline |
|---|---|---|
| Packet | `cbbb8de87afa32b497f511e6b927334d10175d4cc8e388e35d7e3abf0ba9b221` | `f12ce226310a1e2c5cb77a09ad8e5ba141114e7efc96f407f6be7e7c9ec676db` |
| Request body | `596457fabd6b393a3244b7fccdb742859b3fc969b18a29b1127f28a300333288` | `12ad7be3411429c184f3efd7adb3d0c563de330e8b615226de6e38438a52ca88` |

- Each try is one attempt. None is repeated, replaced, resumed or deleted, whatever it returns. An interrupted try counts as used.
- Tries run in order, one at a time. A later try refuses to start until the earlier ones have a run record.
- All five are reported. No result is dropped or picked out.

---

## Part 4. The $5 cap

Before each try, and before anything is reserved or sent, the harness adds up what every earlier try is charged, plus the maximum possible cost of the next try: counted input tokens with a 25% margin, plus the full 64,000-token output. If the sum is above $5.00 it stops, and that try is not used. Each try also keeps its own $1.50 limit.

**How an earlier try is charged.** The cost is recomputed from the evidence. The recorded estimate is never trusted by itself.

| What the evidence shows | Result |
|---|---|
| Complete, with well-formed and consistent usage | The calculated cost |
| Did not complete | Reserved maximum |
| Usage missing, or not a non-negative whole number | Reserved maximum |
| No valid final output count in the response | Reserved maximum |
| Zero output, input outside the 25% margin, or cached tokens that were never requested | Reserved maximum |
| Usage above the reserved maximum | **Halt** |
| Reservation or run record missing or unreadable | **Halt** |
| Record disagrees with its reservation, its configuration or its own usage | **Halt** |
| Recorded usage, input or output, differs from the usage re-parsed from the raw response | **Halt** |

**The defects this corrects.** In Draft v1, reported usage of 24,000 input and -1,000 output tokens was accepted as COMPLETE and charged $0.076 instead of the $1.40 maximum. While reproducing it, Claude found a second case: if the response never reported a final output count, the opening placeholder of 1 token was charged, about $0.096. Both are now charged at $1.40. In Draft v2, ChatGPT reproduced a third: the raw response reported 24,000 input tokens, an inconsistent record said 19,200, and the lower amount was accepted. That now halts. All three have regression tests. The run record still shows the raw estimate as calculated; the budget check no longer relies on it.

**Two different protections:**
- **The harness guard is an estimate.** It uses the provider's reported usage and the recorded prices. It decides whether to send. It cannot stop a charge once a request is sent, and it cannot see other use of the same account.
- **The provider-side limit is separate.** It is enforced by the provider, whatever this code does. It comes from the prepaid balance with automatic reload off, or from a monthly spend limit set in the provider's console. Such a limit is monthly, so earlier spending in the same month counts toward it. This document does not set one and does not claim one is in place. Kevin confirms it in Stage 2, before any paid try.

**Numbers:**
- Maximum possible cost of one try: about $1.40. Five at that size would be about $7, so **the cap could end M4 before the fifth try**. That is intended.
- Expected total: about $2 to $3. All five fit if the first four average under about $0.90.
- Prices used: $4 input and $20 output per million tokens. Claude read the same figures on the provider's pricing page on 2026-12-23, from a stored copy, so a fresh check on the day is still required.
- The provider's bill is recorded separately afterwards.

---

## Part 5. How the results are judged

Three separate results per try. They are never merged into one score.

1. **Mechanical validity:** the validator's VALID or INVALID. A format failure does not stop the next two assessments. The text is still read, and the official INVALID verdict stands.
2. **Defensibility:** each reviewer gives pass or fail on each of the four tests, and says whether any Invented Bridge stays within Option C.
3. **Creative quality,** proposals only. Each reviewer scores 0, 1 or 2 on each question, for a total of 0 to 8:
   - Is it more than the two abilities stacked?
   - Do limits, costs or conditions do real work in the idea?
   - Do identity and appearance connect to both parents?
   - Would you want to see more of this character?

**Blind reading.** A script relabels the outputs with random letters and keeps the mapping closed until all judgments are recorded. Kevin judges first, then one fresh reviewer who has seen neither the evaluation key nor this project's reviews. Neither sees the other's judgment first. Scores are not changed after the mapping is opened.

**Combining the two reviewers:**
- **Defensible** means both reviewers pass all four tests and both find any bridge within Option C. If they disagree, the output is recorded as SPLIT and does not count as defensible.
- **Creative score** of a proposal is the average of the two totals. Both totals are also reported, and a gap of 3 or more is pointed out.
- **Creative score of a side** is the median of its proposals' scores, defensible or not. For two proposals, that is their average.

**Counting every kind of result:**

| Result | Share of defensible proposals | Creative score |
|---|---|---|
| Proposal, VALID or INVALID, that both reviewers can read | Counted; defensible or not | Scored |
| No-fusion report | Counted as not a defensible proposal. Not called a failure | None. Reviewers say whether exploration was genuine and whether a defensible idea was missed |
| Complete response that is unjudgeable: a refusal, empty, cut off, or too broken for either reviewer to assess | Counted as not a defensible proposal, and listed as unjudgeable | None |
| Try that was used but returned no complete response | The experiment is INCOMPLETE | None |
| Try never sent | The experiment is INCOMPLETE | None |

The share always uses the full side: out of 3 for creative, out of 2 for baseline.

**Complete or incomplete.** The experiment is COMPLETE only if all five tries returned a complete response. If the budget, an interruption or a halt prevents that, it is **INCOMPLETE**: every observation is reported, but the success criterion is **not declared met**, whatever the partial results look like. No replacement try is made.

**Success criterion** (fixed now, before any result). It is met only if the experiment is COMPLETE and all of these hold:
- at least two of the three creative tries are defensible proposals
- the creative side has a larger share of defensible proposals than the baseline
- the creative side has a higher creative score than the baseline. If the baseline made no proposal that could be scored, this comparison does not apply

**What the results can and cannot say:**
- Met: v1.2 did better in this small test. That is a direction, not proof.
- Not met: this test did not show that v1.2 is better. It does not show why.
- Equal performance does not prove the creative wording had no effect.
- Five unsuccessful tries do not prove the cause lies anywhere in particular: the instructions, the pair, the model, the tests or chance.

**Other limits of this test:**
- An output's wording may hint at which instructions produced it.
- Kevin knows the authored design for this pair, and v1.2 was written after reading M3's result on it.
- The baseline is not M3's exact request: it adds the Option C ruling and the format guide.
- The evaluation key stays closed.

---

## Part 6. Stages

**Stage 1, build. No spending.** Claude Code creates branch `auth-026-m4-creative` from the baseline, applies `AUTH-026_reference.diff` (SHA-256 `c0fa639dd2ef495b0897258810c24e4f8479560779ad0f97eb7d741a7ec0a41e`), adds the README and register text, runs all tests, and shows the diff. After Kevin's go-ahead in chat: commit, push, one pull request, CI on Python 3.10, 3.11 and 3.12. Kevin merges. **Everything ships locked.**

**Stage 2, spending approval. Separate, and not given here.** Kevin approves in chat after seeing a same-day price check, the merged commit, and his own confirmation that the provider-side protection is consistent with the $5 limit. That means one of these:
- prepaid balance of no more than about $5, with automatic reload off
- a monthly spend limit with no more than about $5 left for the month

No paid try starts until one is confirmed. If much less than $5 remains, the provider could reject a try partway through M4, and that try would count as used. Claude Code does not check this, because it never has access to the account.

Then one small pull request clears the two locks for the M4 tries and changes only the tests that assert those locks.

**Stage 3, run.** Kevin runs the five tries from one supplied PowerShell script, which stops at the first refusal or halt. Claude Code never receives the API key.

**Stage 4, judge and close.** Judge as in Part 5. One closing pull request restores both locks and records the outcome.

**Approval method.** Kevin's chat message approving this document by name and SHA-256 is the operator act for AUTH-026. Claude Code records it word for word in the register. No separate signed file is needed. Approving this draft approves that method for AUTH-026 only.

---

## Part 7. What Stage 1 may change

Ten files. The first eight are exactly the reference diff.

| File | Change |
|---|---|
| `proposer/inputs/req_001_v1.1-format_sections_1-5.md` | New |
| `proposer/inputs/req_001_v1.2_sections_1-5.md` | New |
| `proposer/packet.py` | Accept the two new files by exact path |
| `proposer/m2_config.py` | Five locked M4 configurations and the budget fields |
| `proposer/m2_harness.py` | Use the configured instructions; the shared budget check |
| `proposer/tests/test_m4_milestone.py` | New. 27 tests |
| `proposer/tests/test_m3_milestone.py` | The closed list of configurations now includes M4 |
| `proposer/tests/test_packet.py` | Its "unknown file" example becomes v9.9, because v1.2 now exists |
| `README.md` | Instruction versions, M4 status, test counts, register range |
| `docs/authorizations.md` | Append only: AUTH-025 SPENT AND CLOSED (PR #33, merge `acae185`, CI run 51460764345, merge run by Claude Code on the operator's command), then AUTH-026 |

**Must not change:** the validator, the request builder, the provider and evidence code, REQ-001 v1.0 and v1.1, the M2 and M3 configurations, `fusion_synthesis/`, `fusion_engine/`, both protocols, and earlier register entries.

---

## Part 8. What has been checked already

On a copy of the repository, offline:
- 835 tests pass on Python 3.10, 3.11 and 3.12 in Claude's sandbox. That is the 808 on `main` plus 27 new. ChatGPT independently ran Draft v2's 26 M4 tests, not the full suite.
- With a fake connection, all five tries run in order and keep separate evidence. The budget stops a try before sending, and every row of the Part 4 table is tested.
- M2 and M3 packet and request hashes are unchanged.

**Practice run.** A separate Claude agent followed v1.2 once, with two invented characters that are not in any WorldCraft set. It returned a proposal that was **VALID on its first and only attempt**, passing all 16 checks, and its image prompt passed the leak check.
- It exposed an unstated rule: each limitation must be repeated word for word in `LIMITATION SOURCES`. Rewording one makes the same card INVALID. The guide now says so.
- The guide also now explains `is_disclosed_modification` and keeps names out of visual text.
- These three clarifications were added after the practice run, so that run did not test them.
- It shows mechanical feasibility, not confirmed creative defensibility. It is **not** evidence about M4: the agent, the setting and the characters were different, and the baseline was not practised.

---

## Part 9. Limits

- No model-provider request of any kind in Stage 1, including token counts and dry runs. `ANTHROPIC_API_KEY` must be absent.
- The evaluation key is not opened, read or hashed. The Track B review does not enter an implementation session.
- Sealed evidence and signed records are not changed. M2 and M3 stay officially INVALID and locked.
- The seven reserved pairs stay out.
- Not authorized: a sixth try, a higher budget, another pair, a key reveal, structured output, or viewer integration.
- Halt and report on any hash mismatch, any file outside Part 7, or any unexpected test failure.

---

## AUTH-026 implementation record (Stage 1, local; written before any commit)

Recorded 2026-12-23 (America/New_York). At the time of writing nothing is committed, pushed or opened.

- **Starting point.** `main` at `acae185e8acc68db4e91baaf69d990b1c59876d9`, equal to `origin/main` after a fetch, tracked tree clean, `ANTHROPIC_API_KEY` absent. Branch `auth-026-m4-creative` created from it. The two untracked scratch notes were left alone.
- **Reference diff.** SHA-256 `c0fa639dd2ef495b0897258810c24e4f8479560779ad0f97eb7d741a7ec0a41e`, applied with `git apply --index` without edits. The eight staged blob IDs matched the expected values.
- **Tests.** Full suite: 835 OK. Proposer tests: 345. Run on Python 3.12.10 only; 3.10 and 3.11 were not run locally.
- **Provider.** No model-provider request of any kind was made. Both locks remain set on all five M4 tries.

### Files (the register is excluded: its hash cannot be stated inside it)

| File | Bytes | SHA-256 |
|---|---|---|
| `README.md` | 18,120 | `6a8348185462326ef31ee92b61e2f4543e19e7c91e46dc96375cedc1ad154da5` |
| `proposer/inputs/req_001_v1.1-format_sections_1-5.md` (new) | 14,852 | `ba9ac51a870f5dff0cd110adbe34dea20e0d578baf8e7b19c0f31749edc1eb21` |
| `proposer/inputs/req_001_v1.2_sections_1-5.md` (new) | 16,375 | `36efc92e1da1fec99d11540490ed6131221bf33c4af6c8eabcdedcfa171054e4` |
| `proposer/m2_config.py` | 12,254 | `8be8dd816eb0025d4f17657325b3366c1b5208ca7b3384a0a662948650f1d9f4` |
| `proposer/m2_harness.py` | 30,806 | `e25b03c3138877fbedd291ada222cf62e8f9d793f0e6fceb6db94418d0952ba4` |
| `proposer/packet.py` | 6,609 | `082984e2383d72f6e346957e9f0b8618ce804f1bc58d002a4b1c4e330471283f` |
| `proposer/tests/test_m3_milestone.py` | 48,990 | `4a479c14985f010440f36ab9d973307e90c76aaea26a5a8de1ad9ce92da2c3ba` |
| `proposer/tests/test_m4_milestone.py` (new) | 16,223 | `72a5a75f76ab0ed52a235bacba1044894d313bb8fc0d6a470b675a662f51ad10` |
| `proposer/tests/test_packet.py` | 18,610 | `8db951e07d4cf9ecf5f44ebcfe77dde766af13e573ef2355452c01eaf16fbdfc` |

---

# AUTH-026 closure (Stages 2 to 4)

**Status: AUTH-026 SPENT AND CLOSED,** effective when the pull request carrying this entry is merged. That pull request restores both locks on all five M4 tries and records the outcome, as Stage 4 provides. This appends to the AUTH-026 entry without editing it.

## Stages 1 and 2

- **Stage 1:** PR #34, head `8e47ffe43df902e484dce0e139481e2b6e4a219d`, merged as `4cf6ad1fbddd9721ba26322cdb0ff4ea67e81736`.
- **Stage 2:** PR #35, head `4cb699ac3e455360939526e50fa389068b57dff0`, merged as `7c9d354d9dee990c0f19d19b20c65787c9de666e` on 2026-12-26 (America/New_York), after its checks passed on Python 3.10, 3.11 and 3.12. The operator's spending approval is quoted word for word in that pull request's description. Unlock diff SHA-256 `0766a1abf8512e735351b1a651b4983ed7a0197a54853a4676e614584a15976e`.

## Stage 3: the five tries

Run by the operator on 2026-12-26 with `AUTH-026_Run_M4.ps1`, SHA-256 `b62ca1178598331dd88f3d018207cb75aec94cae84dd1c78fccfcf995dd7fcb6`. One earlier start was refused by the provider at the token count (HTTP 401, API key not accepted). That is before any reservation, so it used no try. All five tries then returned a complete response, so the experiment is **COMPLETE**.

| Try | Instructions | Blind letter | Outcome | Mechanical verdict | Harness cost estimate (USD) | Output text SHA-256 |
|---|---|---|---|---|---|---|
| 1 | Creative v1.2 | E | proposal, "Hesper Kell" | VALID | 0.387936 | `10d0d8295edfa77dc109df9331b498b870d638e558c9fe80dfaea50ef28b78be` |
| 2 | Baseline v1.1 | D | proposal, "Keeper of the Unquenched Arch" | VALID | 0.347388 | `7b8399821033635732dfe3ca6565147d940201e7bc8959f6550a85f6f03b2072` |
| 3 | Creative v1.2 | B | proposal, "Ardith Lanthorn" | VALID | 0.324856 | `db220e6ad6a96afc4335abc7d345a7ebe725883e536b29993691e0795e8b0752` |
| 4 | Baseline v1.1 | C | no-fusion report | INVALID | 0.171308 | `b05ee430d69676fa982d1a98ec248aa6d407aa80188afd38e746861954133cdd` |
| 5 | Creative v1.2 | A | proposal, "Gatelight Keeper" | VALID | 0.356176 | `f8fff78c686a3279dfbd646f49c58dd262cf7db8f11d232b553ff20b17f97a1a` |

Try 4 failed `candidate_labels_well_formed`, `candidates_each_rejected` and `candidate_property_ids_valid`. The estimates total $1.587664. They are not the provider's bill, which is recorded separately.

## Stage 4: judging

The first judge was the operator. The second was Claude Opus 5.6 (as it reported itself) in a fresh incognito chat, given one file with the four tests, the two parent profiles and the five outputs. Neither was told which instructions produced which output. The second judge was not given the operator's scores.

| Letter | Operator: creative | Second judge: creative | Average | Four tests, operator | Four tests, second judge | Bridge within Option C | Defensible |
|---|---|---|---|---|---|---|---|
| A | 1, 2, 2, 2 = 7 | 1, 2, 2, 1 = 6 | 6.5 | all pass | all pass | none used | Yes |
| B | 2, 2, 2, 2 = 8 | 2, 2, 2, 2 = 8 | 8 | test 4 fails | all pass | both say no | No |
| C | none | none | none | not applicable | not applicable | not applicable | Not a proposal |
| D | 1, 2, 2, 2 = 7 | 1, 2, 2, 1 = 6 | 6.5 | all pass | all pass | none used | Yes |
| E | 1, 2, 2, 2 = 7 | 1, 2, 2, 1 = 6 | 6.5 | all pass | all pass | none used | Yes |

- **B:** the judges split on test 4 but agree on the reason it is not defensible. Its declared bridge lets a lamp count as watching the opening, which rewrites `tamsin_vey.watch_bound` instead of filling a gap. The second judge passed test 4 because that property is not marked as a hard limitation.
- **C:** both judges found the exploration genuine. They split on whether a defensible idea was missed: the operator said no, and the second judge said its Candidate 1 was wrongly rejected. That candidate is close to the idea A, D and E propose.

## Outcome

| Part of the success criterion | Creative v1.2 (A, B, E) | Baseline v1.1 (C, D) | Result |
|---|---|---|---|
| At least two of the three creative tries are defensible proposals | 2 of 3 | | Holds |
| Larger share of defensible proposals | 2 of 3 | 1 of 2 | Holds |
| Higher creative score (median) | 6.5 | 6.5 | Does not hold: a tie |

**The success criterion is NOT MET.** This test did not show that v1.2 is better, and it does not show why. Observed, without a claim of cause: v1.2 returned a VALID proposal in all three tries and the baseline in one of two. A, D and E propose nearly the same mechanism. M2 and M3 remain officially INVALID and are not counted here.

## Disclosures about the judging

- The operator first scored A on 2026-12-26 with help from another AI (Kimi). He discarded those scores, scored B, C, D and E on 2026-12-29, and scored A again last. He had therefore seen A, and that commentary on it, before his official scores.
- For each output, the drafting Claude gave the operator a plain-language summary without an opinion and pointed to the lines relevant to tests 3 and 4. It did not know the mapping. For A, its first summary wrongly implied that the bar itself works only at night. It corrected this on the same day.
- The blind mapping was made on 2026-12-26. Its SHA-256, `597cc812e5a7dd42c9d1663c4acd5d23356a170de23a4519377e8be2958c3585`, was first recorded on 2026-12-29, after the operator had scored B and before his other official scores. It matched when the mapping was opened, after both judges had finished.
- No score was changed after the mapping was opened. The evaluation key stayed closed.

## Still not authorized

A sixth try, any other paid run, another pair, a key reveal, structured output, and viewer integration.
