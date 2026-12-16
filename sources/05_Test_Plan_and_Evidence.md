# Test Plan and Evidence

Arnesh Munj, Roll No. 150096725034
Semester III End-Semester Project
Software Engineering & Project Management
B.Tech CSE 2025–29, ITM Skills University


## 1. Scope and exit criteria

Plan rule, integration, functional and non-functional verification for the MVP. Student A owns acceptance traceability, Student B owns scenario and regression execution, Student C reviews moderation cases, and Student D owns integration and environment setup. Candidate entry requires M3, stable interfaces, critical test data, approved venue and policy fixtures, and a clean staging seed. Start local rule checks with the SRS/design baseline and the supplied test data.

Local reference exit requires every baseline test to pass and any deliberate mutation to fail its targeted case. Product exit additionally requires all Must acceptance tests, availability and operational evidence as applicable, a recoverable backup, and triage of open defects before pilot closure. The local harness runs with Python standard-library dependencies. It uses isolated in-memory listing fixtures and a separate mutation process. It exercises sequential domain rules, with product identity, database atomicity, web UI, operational security and pilot availability planned.

## 2. Partitions and decision tables

| Input or decision | Valid | Invalid | Cases |
| --- | --- | --- | --- |
| Price | Parseable in-range text | Missing, malformed, excess precision, below or above bounds | P01–P15 |
| Condition | Integers 1–5 | Out of bounds, fractional, missing or wrong type | C01–C10 |
| Text fields | Trimmed valid title, author and edition, optional valid/absent ISBN | Blank, overlong, wrong ISBN syntax | TX-01–04, WEB-02 |
| Eligibility | Verified student | Anonymous, failed or expired verification | SC-01, WEB-01 |
| Authorization | Verified owner, participant or role | Outsider, other owner or unauthorized moderator | SC-04–05, SC-09, M01 |
| Moderation | Authorized pending decision in policy | Wrong role/state/action, prohibited approval, absent rejection reason | M01–M10, SC-15 |
| Reservation | Eligible non-owner, Active and unclaimed | Owner, guest, unpublished or unavailable listing | SC-06–08, WEB-06 |
| Sale completion | Both original participants, accepted plan, time reached | Outsider, early or no plan, repeat, canceled reservation | SC-09–11, SC-13–14 |

### 2.1 Price decision table

Evaluate the columns in order. Present means a value other than an empty string or absent value. Syntax means ASCII digits with optional leading minus and optional decimal component. Precision means up to two fractional digits. Below and above compare normalized paise with the inclusive bounds. Y = yes, N = no and “–” means unused because an earlier condition already decides the result. A normalized value cannot be both below the lower bound and above the upper bound. A value that fails syntax has no monetary magnitude to compare.

| ID | Present | Syntax | ≤2 dp | Below | Above | Action | Test |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PD-1 | N | – | – | – | – | Reject missing | P09, P14 |
| PD-2 | Y | N | – | – | – | Reject malformed | P08, P13, P15 |
| PD-3 | Y | Y | N | – | – | Reject precision | P10 |
| PD-4 | Y | Y | Y | Y | N | Reject below minimum | P01, P11 |
| PD-5 | Y | Y | Y | N | N | Accept and convert to paise | P02–P06, P12 |
| PD-6 | Y | Y | Y | N | Y | Reject above maximum | P07 |

### 2.2 Moderation decision table

Role and PendingReview gates precede action selection. The policy flag is moderator-supplied within the scenario. A recognized action is Approve or Reject. A reason requires nonblank text. For Reject, the policy flag is immaterial because both permitted and prohibited items can be rejected with a reason. Publish is unavailable under a prohibited flag. A successful decision persists an audit record with reviewer and states. Denials do not change status.

| ID | Role | Pending | Action | Prohibited | Reason | Result | Test |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MD-1 | N | – | – | – | – | Deny | M01 |
| MD-2 | Y | N | – | – | – | Wrong state | M02 |
| MD-3 | Y | Y | Invalid | – | – | Invalid action | M03 |
| MD-4 | Y | Y | Approve | Y | – | Block prohibited approval | M04 |
| MD-5 | Y | Y | Approve | N | – | Publish and audit | M05 |
| MD-6 | Y | Y | Reject | – | N | Require reason | M06, M09, M10 |
| MD-7 | Y | Y | Reject | – | Y | Reject and retain reason | M07, M08 |

## 3. Reference test cases and actual results

Price nominal value is ₹650.50. The validity increment is one paise. Condition uses one integer step and nominal value 3. Text examples are synthetic fixtures. The full inputs, action lists and raw expected/observed values appear in the machine-readable case and run files.

| Case | Input (₹) | Purpose | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| P01 | “0.99” | Lower − one paise | below | below | PASS |
| P02 | “1.00” | Lower bound | ok (100 paise) | ok (100 paise) | PASS |
| P03 | “1.01” | Lower + one paise | ok (101 paise) | ok (101 paise) | PASS |
| P04 | “650.50” | Nominal | ok (65050 paise) | ok (65050 paise) | PASS |
| P05 | “4999.99” | Upper − one paise | ok (499999 paise) | ok (499999 paise) | PASS |
| P06 | “5000.00” | Upper bound | ok (500000 paise) | ok (500000 paise) | PASS |
| P07 | “5000.01” | Upper + one paise | above | above | PASS |
| P08 | “ten” | Text input | malformed | malformed | PASS |
| P09 | Absent | Absent | missing | missing | PASS |
| P10 | “10.001” | Excess precision | precision | precision | PASS |
| P11 | “-25” | Negative | below | below | PASS |
| P12 | “10.9” | Single decimal | ok (1090 paise) | ok (1090 paise) | PASS |
| P13 | True | Unexpected type | malformed | malformed | PASS |
| P14 | Empty text | Empty | missing | missing | PASS |
| P15 | “1e2” | Exponent notation | malformed | malformed | PASS |

| Case | Input | Purpose | Expected valid | Actual valid | Status |
| --- | --- | --- | --- | --- | --- |
| C01 | 0 | Below minimum | False | False | PASS |
| C02 | 1 | Minimum | True | True | PASS |
| C03 | 2 | Minimum + 1 | True | True | PASS |
| C04 | 3 | Nominal | True | True | PASS |
| C05 | 4 | Maximum − 1 | True | True | PASS |
| C06 | 5 | Maximum | True | True | PASS |
| C07 | 6 | Above maximum | False | False | PASS |
| C08 | 2.5 | Fractional | False | False | PASS |
| C09 | Absent | Absent | False | False | PASS |
| C10 | “3” | String instead of integer | False | False | PASS |

| Cases | Application | Expected / observed result | Status |
| --- | --- | --- | --- |
| TX-01–04 | Listing field partitions | Accept complete fixture. Reject blank title, overlong edition and invalid ISBN. | 4/4 pass |
| M01–M10 | Moderation decisions | Observed denial, wrong state, invalid action, prohibited block, publish decision and reasoned rejection match rules. | 10/10 pass |
| SC-01 | Unverified caller denied | forbidden. Final state Draft. | PASS |
| SC-02 | Validate then submit | invalid_fields, submitted. Final state PendingReview. | PASS |
| SC-03 | Reason recorded and rejected listing resubmitted | reject, edited, submitted. Final state PendingReview. | PASS |
| SC-04 | Pending edit and outsider withdrawal denied | wrong_state, forbidden. Final state PendingReview. | PASS |
| SC-05 | Active editing hides listing and requires another review | forbidden, edited, submitted. Final state PendingReview. | PASS |
| SC-06 | Sequential duplicate reservation control | reserved, conflict. Final state Reserved. | PASS |
| SC-07 | Owner and guest cannot reserve | forbidden, forbidden. Final state Active. | PASS |
| SC-08 | Unpublished listing cannot be reserved | conflict. Final state PendingReview. | PASS |
| SC-09 | Only participants can cancel and free the listing | forbidden, canceled, reserved. Final state Reserved. | PASS |
| SC-10 | Cancel after first confirmation and clear old plan and confirmations | waiting, canceled, reserved, not_ready. Final state Reserved. | PASS |
| SC-11 | Time gate, two distinct confirmations and replay | forbidden, forbidden, not_ready, waiting, duplicate, complete, duplicate. Final state Sold. | PASS |
| SC-12 | Reserved edit and withdrawal denied and Withdrawn remains terminal | wrong_state, wrong_state, canceled, withdrawn, conflict. Final state Withdrawn. | PASS |
| SC-13 | Accepted plan is required | not_ready. Final state Reserved. | PASS |
| SC-14 | Seller can confirm first and completed exchange cannot be canceled | waiting, complete, wrong_state. Final state Sold. | PASS |
| SC-15 | Prohibited approval fails before reasoned rejection | prohibited, reject. Final state Rejected. | PASS |
| SC-16 | Pending listing can be withdrawn by owner | withdrawn. Final state Withdrawn. | PASS |

## 4. Planned and deferred product verification

Run product cases in a staging environment with synthetic accounts, a database, a campus identity stub first and an authorized provider integration session later. Retain machine logs, screenshots or the relevant metric export per case. Planned product tests have no actual result. Deferred rows apply only after future scope approval.

| Case / requirement | Procedure | Expected | Status |
| --- | --- | --- | --- |
| WEB-01 / FR-01 | In staging use valid, missing and expired campus assertions. Inspect the server session. | Only a valid assertion creates member access. | Planned |
| WEB-02 / FR-02 | Submit a valid form followed by a missing title and invalid price on fresh drafts. | Valid input creates one pending entry. Invalid input preserves draft with field-specific errors. | Planned |
| WEB-03 / FR-03 | Seed same-title books in Active and Reserved. Filter title, ISBN, price and condition and advance page. | Only matching Active books display in stable ID order. Malformed bounds return validation error. | Planned |
| WEB-04 / FR-04 | Replay MD-1–MD-7 through the moderator interface and query persisted queue/audit. | Only successful decisions update status. Every rejection includes reason. | Planned |
| WEB-05 / FR-05 | Reject a listing, edit and resubmit as owner. Try edit as another verified student. | Original ID persists and outsider denied. Pending remains hidden. | Planned |
| WEB-06 / FR-06 | Send two simultaneous reserve API requests from different verified non-owners. | One succeeds, one conflicts and storage has one live reservation. | Planned |
| WEB-07 / FR-07 | Send condition enquiry and fixed reply. Check views and API as seller, buyer, unrelated account and reviewer. | Only participants and authorized reviewer can access fixed content. No personal contact in public payload. | Planned |
| WEB-08 / FR-08 | Propose a valid location/time, try unapproved venue and past time, accept and cancel as participant. | Valid plan becomes private and accepted. Invalid plans rejected. Cancellation releases listing and resets confirmations. | Planned |
| WEB-09 / FR-09 | Attempt early confirmation, submit both eligible confirmations and replay. Query persisted exchange. | Only two valid distinct confirmations produce exactly one exchange. | Planned |
| WEB-10 / FR-10 | Seed republish and completion replays, excluded test records and events across both semester boundaries. | Half-open interval counts distinct eligible first publishes and exchanges. Outsiders denied. | Planned |
| DEF-11 / FR-11 | Send two ordered messages and retry first idempotency key. Request conversation as outsider. | Exactly two ordered messages to participants only. | Deferred |
| DEF-12 / FR-12 | Use provider sandbox to send success, failure and duplicate events across two reservations. | Payment records show correct outcomes and deduplication independently of exchange state. | Deferred |

### 4.1 NFR verification procedures

| Case / requirement | Planned procedure | Threshold | Actual |
| --- | --- | --- | --- |
| NV-01 / NFR-01 | Seed 30 submitted listings in staging including 10 prohibited and 10 discretionary rejections. Attempt bypass and export matching status/audit records. Include admin API. | 30/30 match policy. Zero bypasses and zero missing required records. | Pending |
| NV-02 / NFR-02 | Exercise 24 anonymous, outsider, wrong-role and revoked-session API attempts plus five aggregate exports. Inspect status and payload. | 24/24 attempts denied without restricted payload. 5/5 exports contain only aggregates. | Pending |
| NV-03 / NFR-03 | Observe 10 consenting campus users using a phone browser with a verified session and prepared book data. Time from listing form open to confirmation. No coaching. | At least 8/10 complete within 180 seconds. | Pending |
| NV-04 / NFR-04 | Run four journeys (sign-in, submit, search, reserve) on one current desktop browser and measure foreground/background contrast on all journey screens. | 4/4 journeys complete without traps and 100% of normal text samples meet 4.5:1. | Pending |
| NV-05 / NFR-05 | Probe sign-in readiness and catalogue every 5 minutes from two locations. A sample succeeds when both probes pass within 5 seconds. Exclude only independently confirmed probe outages. Count maintenance. | At least 99.0% of valid paired samples pass and at least 95% of scheduled pairs are valid. | Pending |
| NV-06 / NFR-06 | Seed 1,000 Active listings and 500 non-Active listings. Run 20 concurrent clients at one mixed-filter search per second each for 10 minutes after a 2-minute warm-up. Include network roundtrip from same region. | p95 ≤ 1,000 ms and HTTP error rate under 1%. | Pending |
| NV-07 / NFR-07 | Restore latest daily backup into isolated staging twice from interruption start. Compare restore timestamp and sample 20 record relationships per run. | 2/2 within RTO and RPO. 40/40 associations intact. | Pending |
| NV-08 / NFR-08 | Compare product CI rule coverage with the 10 BR IDs after every candidate build. Verify a deliberately failing rule check blocks promotion. | 10/10 have a passing automated case and one injected regression blocks promotion. | Pending |

## 5. Defect log and metrics

### Executed reference run

55/55 cases passed on the clean reference. The seeded pre-fix run returned one failure (SD-01, P06). Retest passed at the original boundary. The log includes confirmed actual values and exit codes.

### Defect density

Defect density = confirmed defects / KLOC. Count only rules.py, the executed reference source, using its 130 nonblank, noncomment physical lines (0.130 KLOC). The count includes imports and docstrings and excludes tests, baseline constants and builders. The clean reference run observed 0 real defects, so the observed density is 0 / 0.130 = 0 defects/KLOC.

Seeded variant demonstration uses the same size because one operator changed. SD-01 contributes 1 / 0.130 = 7.69 seeded defects/KLOC.

### Defect removal efficiency

DRE = pre-release removed / (pre-release removed + post-release defects) × 100%. The illustrative cohort closes at pilot day 30. SD-01 was removed in the demonstration before the illustrated release boundary. IE-01 represents one unique illustrated escape on pilot day 12. DRE = 1 / (1 + 1) × 100% = 50% for this demonstration cohort. Repeated detections of one defect do not add another defect.


The real observed defect cohort is this executed reference suite. The deliberate seed replaces the upper-bound guard with an exclusive comparison in a temporary copy. Its failure at the exact ₹5,000.00 boundary and passing clean retest demonstrate the case’s effectiveness. The hypothetical escape represents a distinct, unobserved post-release defect used solely to illustrate the formula.

Production observation has not occurred. Empirical DRE is unavailable, and the empty empirical denominator would be undefined. A visible pass rate for this small rule sample cannot estimate marketplace quality. A one-line seeded change can strongly affect the density of a tiny sample. No extrapolation to a production-sized codebase is justified.

### 5.1 Evidence files

- `sources/test_cases.json` contains local and product test cases.
- `evidence/test_runs.json` records environment, exit codes, inputs, expected and actual results for each run.
- `evidence/test_console.txt` records the harness summary.
- `evidence/defects.csv` identifies the deliberate seed and illustrated escape, including retest provenance.
- `evidence/metrics.json` contains inputs, denominators and computed metric outputs.
