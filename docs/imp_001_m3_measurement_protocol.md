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
