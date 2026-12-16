# Test Plan and Evidence

## 1. Scope and exit criteria

Plan rule, integration, functional and non-functional verification for the MVP. Student A owns acceptance traceability, Student B owns scenario and regression execution, Student C reviews moderation cases, and Student D owns integration and environment setup. Candidate entry requires M3, stable interfaces, critical test data, approved venue and policy fixtures, and a clean staging seed. Start local rule checks with the SRS/design baseline and the supplied test data.

Local reference exit requires every baseline test to pass and any deliberate mutation to fail its targeted case. Product exit additionally requires all Must acceptance tests, availability and operational evidence as applicable, a recoverable backup, and triage of open defects before pilot closure. The local harness runs with Python standard-library dependencies. It uses isolated in-memory listing fixtures and a separate mutation process. It exercises sequential domain rules, with product identity, database atomicity, web UI, operational security and pilot availability planned.

## 2. Partitions and decision tables

{{partitions}}

### 2.1 Price decision table

Evaluate the columns in order. Present means a value other than an empty string or absent value. Syntax means ASCII digits with optional leading minus and optional decimal component. Precision means up to two fractional digits. Below and above compare normalized paise with the inclusive bounds. Y = yes, N = no and “–” means unused because an earlier condition already decides the result. A normalized value cannot be both below the lower bound and above the upper bound. A value that fails syntax has no monetary magnitude to compare.

{{price_decisions}}

### 2.2 Moderation decision table

Role and PendingReview gates precede action selection. The policy flag is moderator-supplied within the scenario. A recognized action is Approve or Reject. A reason requires nonblank text. For Reject, the policy flag is immaterial because both permitted and prohibited items can be rejected with a reason. Publish is unavailable under a prohibited flag. A successful decision persists an audit record with reviewer and states. Denials do not change status.

{{mod_decisions}}

## 3. Reference test cases and actual results

Price nominal value is ₹650.50. The validity increment is one paise. Condition uses one integer step and nominal value 3. Text examples are synthetic fixtures. The full inputs, action lists and raw expected/observed values appear in the machine-readable case and run files.

{{price_bva}}

{{condition_bva}}

{{reference_results}}

## 4. Planned and deferred product verification

Run product cases in a staging environment with synthetic accounts, a database, a campus identity stub first and an authorized provider integration session later. Retain machine logs, screenshots or the relevant metric export per case. Planned product tests have no actual result. Deferred rows apply only after future scope approval.

{{product_tests}}

### 4.1 NFR verification procedures

{{nfr_tests}}

## 5. Defect log and metrics

{{metrics}}

The real observed defect cohort is this executed reference suite. The deliberate seed replaces the upper-bound guard with an exclusive comparison in a temporary copy. Its failure at the exact ₹5,000.00 boundary and passing clean retest demonstrate the case’s effectiveness. The hypothetical escape represents a distinct, unobserved post-release defect used solely to illustrate the formula.

Production observation has not occurred. Empirical DRE is unavailable, and the empty empirical denominator would be undefined. A visible pass rate for this small rule sample cannot estimate marketplace quality. A one-line seeded change can strongly affect the density of a tiny sample. No extrapolation to a production-sized codebase is justified.

### 5.1 Evidence files

- `sources/test_cases.json` contains local and product test cases.
- `evidence/test_runs.json` records environment, exit codes, inputs, expected and actual results for each run.
- `evidence/test_console.txt` records the harness summary.
- `evidence/defects.csv` identifies the deliberate seed and illustrated escape, including retest provenance.
- `evidence/metrics.json` contains inputs, denominators and computed metric outputs.
