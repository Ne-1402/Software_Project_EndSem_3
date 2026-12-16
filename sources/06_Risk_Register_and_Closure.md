# Risk Register and Closure

Arnesh Munj, Roll No. 150096725034
Semester III End-Semester Project
Software Engineering & Project Management
B.Tech CSE 2025–29, ITM Skills University


## 1. Risk scoring

Score probability from 1 (rare under current controls), 2 (unlikely), 3 (plausible at least once), 4 (likely with present constraints), to 5 (expected without intervention). Score impact from 1 (minor rework), 2 (local task delay), 3 (a work package or pilot metric impaired), 4 (candidate release or major workflow impaired), to 5 (pilot suspended, exam crossing or severe trust impact).

Exposure = probability × impact. It is an ordinal planning score. Scores 15–25 are high, 8–14 medium and 1–7 low. Break ties by higher impact, then ascending stable risk ID. Residual risk is the qualitative forecast after mitigation. Reassess risk owners and scores at M1 and review according to the register.

| Impact / P | 1 Rare | 2 Unlikely | 3 Plausible | 4 Likely | 5 Expected |
| --- | --- | --- | --- | --- | --- |
| Impact 5 | — | RK-06, RK-09 | RK-03 | RK-01 | — |
| Impact 4 | — | RK-11 | RK-04, RK-08, RK-10 | RK-02 | — |
| Impact 3 | — | — | RK-07 | RK-05 | — |
| Impact 2 | — | — | — | — | — |
| Impact 1 | — | — | — | — | — |

| Rank | Risk ID | Category | Owner | P | I | Exposure | Residual |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | RK-01 | Schedule | Student A | 4 | 5 | 20 | Medium |
| 2 | RK-02 | Scope | Student A | 4 | 4 | 16 | Medium |
| 3 | RK-03 | Identity | Student D | 3 | 5 | 15 | Medium |
| 4 | RK-04 | Catalogue abuse | Student C | 3 | 4 | 12 | Medium |
| 5 | RK-08 | Integration | Student D | 3 | 4 | 12 | Medium |
| 6 | RK-10 | Adoption | Student A | 3 | 4 | 12 | Medium |
| 7 | RK-05 | Operations | Student C | 4 | 3 | 12 | Medium |
| 8 | RK-06 | Privacy | Student D | 2 | 5 | 10 | Medium |
| 9 | RK-09 | Data loss | Student B | 2 | 5 | 10 | Medium |
| 10 | RK-07 | Moderation capacity | Student C | 3 | 3 | 9 | Low |
| 11 | RK-11 | Policy dependency | Student D | 2 | 4 | 8 | Low |

## 2. Detailed risk register

### RK-01  Schedule

**Owner** Student A. **Exposure** 4 × 5 = 20. **Rank** 1. **Residual** Medium.

**Cause, event and effect** Coursework compresses staffed weekdays and pushes integration toward exams.

**Trigger and cadence** Any student projects under 12 h next week, or finish exceeds Week 8. Weekly and each milestone.

**Response** Reforecast actual capacity weekly and keep exam weeks blocked.

**Contingency** Freeze Must scope, move documentation in parallel if feasible, resume after Week 10 if needed.

### RK-02  Scope

**Owner** Student A. **Exposure** 4 × 4 = 16. **Rank** 2. **Residual** Medium.

**Cause, event and effect** Pressure to add chat or checkout increases integration effort and threatens baseline dates.

**Trigger and cadence** Any deferred feature is requested for the MVP or approved changes add over 12 h. Weekly and on change.

**Response** Require impact assessment and retain the baseline Must backlog.

**Contingency** Defer change or rebaseline with explicit substitution and mentor review.

### RK-03  Identity

**Owner** Student D. **Exposure** 3 × 5 = 15. **Rank** 3. **Residual** Medium.

**Cause, event and effect** A weak verification path lets outsiders act as students and misuse handovers.

**Trigger and cadence** One successful staging bypass or more than five failed assertions per account in 15 min. Each build and daily in pilot.

**Response** Verify trusted campus assertions and deny privileges on failure.

**Contingency** Suspend affected access, expire sessions and review audit evidence before resuming.

### RK-04  Catalogue abuse

**Owner** Student C. **Exposure** 3 × 4 = 12. **Rank** 4. **Residual** Medium.

**Cause, event and effect** Counterfeit, pirated or unrelated books reach buyers after weak moderation.

**Trigger and cadence** One prohibited listing is published. Daily in pilot.

**Response** Pre-publication queue with reasons and reviewer guidance.

**Contingency** Withdraw offending public records and review related queue entries.

### RK-08  Integration

**Owner** Student D. **Exposure** 3 × 4 = 12. **Rank** 5. **Residual** Medium.

**Cause, event and effect** Interface changes introduce state mismatches across listing and exchange modules.

**Trigger and cadence** One broken contract case or duplicate exchange in staging. Each merge and milestone.

**Response** Freeze request/response contracts at M2 and run regressions before M3.

**Contingency** Revert candidate and isolate affected path pending retest.

### RK-10  Adoption

**Owner** Student A. **Exposure** 3 × 4 = 12. **Rank** 6. **Residual** Medium.

**Cause, event and effect** Low awareness yields too few campus books and exchanges.

**Trigger and cadence** By pilot Week 4 fewer than 100 listings or 30 exchanges are recorded. Weekly in pilot.

**Response** Use campus outreach and monitor separate adoption counts.

**Contingency** Run targeted onboarding with participating campus groups.

### RK-05  Operations

**Owner** Student C. **Exposure** 4 × 3 = 12. **Rank** 7. **Residual** Medium.

**Cause, event and effect** Participants miss handovers and tie up inventory.

**Trigger and cadence** Over 20% cancellations/no-shows in a cohort of at least 20 reservations. Weekly in pilot.

**Response** Use agreed meeting plans and visible cancellation.

**Contingency** Ask participants to release stalled reservations and review policy.

### RK-06  Privacy

**Owner** Student D. **Exposure** 2 × 5 = 10. **Rank** 8. **Residual** Medium.

**Cause, event and effect** Private enquiry or account information is exposed in search or reporting.

**Trigger and cadence** One private field appears in a public or aggregate payload. Each build and daily in pilot.

**Response** Use allowlisted output fields and fixed enquiry choices.

**Contingency** Restrict affected endpoints, revoke exposed access if relevant, investigate logs.

### RK-09  Data loss

**Owner** Student B. **Exposure** 2 × 5 = 10. **Rank** 9. **Residual** Medium.

**Cause, event and effect** Store failure or a bad migration deletes listings or exchanges.

**Trigger and cadence** Backup older than 24 hours or restore exceeds 4 hours. Daily backup and every candidate.

**Response** Daily backup and isolated restore drill.

**Contingency** Pause writes, restore verified backup and reconcile exchange records.

### RK-07  Moderation capacity

**Owner** Student C. **Exposure** 3 × 3 = 9. **Rank** 10. **Residual** Low.

**Cause, event and effect** Queue volume grows faster than student reviewers can process it.

**Trigger and cadence** Over 20 pending records or oldest pending item exceeds 48 hours. Daily in pilot.

**Response** Batch policy checks and rotate review duty.

**Contingency** Use a standby reviewer and pause new listing intake if needed.

### RK-11  Policy dependency

**Owner** Student D. **Exposure** 2 × 4 = 8. **Rank** 11. **Residual** Low.

**Cause, event and effect** Campus account or handover policy approval is delayed and blocks pilot readiness.

**Trigger and cadence** Integration access unavailable at M2 or safe venues unconfirmed at M3. Each milestone.

**Response** Request eligibility and venue constraints during elicitation.

**Contingency** Keep pilot closed while testing with a staging identity stub and sample venue data.


## 3. Mitigation, monitoring and management

### RK-01  Schedule (rank 1)

**Mitigation** Reforecast actual capacity weekly and keep exam weeks blocked.

**Monitoring** Student A checks the threshold. Any student projects under 12 h next week, or finish exceeds Week 8. Review cadence is weekly and each milestone.

**Management** Freeze Must scope, move documentation in parallel if feasible, resume after Week 10 if needed.

### RK-02  Scope (rank 2)

**Mitigation** Require impact assessment and retain the baseline Must backlog.

**Monitoring** Student A checks the threshold. Any deferred feature is requested for the MVP or approved changes add over 12 h. Review cadence is weekly and on change.

**Management** Defer change or rebaseline with explicit substitution and mentor review.

### RK-03  Identity (rank 3)

**Mitigation** Verify trusted campus assertions and deny privileges on failure.

**Monitoring** Student D checks the threshold. One successful staging bypass or more than five failed assertions per account in 15 min. Review cadence is each build and daily in pilot.

**Management** Suspend affected access, expire sessions and review audit evidence before resuming.


## 4. Academic closure-readiness note

The academic baseline passes its local artifact and rule checks subject to the verification limits in the README and compliance matrix. The proposed product remains at planning and rule-reference stage. Review this package using the checklist and assign future pilot work before product acceptance.

| Deliverable | Readiness criterion | Status |
| --- | --- | --- |
| SRS | 12 FRs, 8 measurable NFRs, rules, scope and traceability | Packaged. Real workshop open. |
| UML | Seven diagrams, sources, exports and consistency notes | Packaged. |
| Plan | WBS, CPM, staff allocation, four checkpoints and blackout | Packaged. |
| Estimate | Supplied inputs intact and calculations reconcile | Packaged. |
| QA | Local tests repeatable with evidence and planned product checks | Reference evidence packaged. Product checks open. |
| Risk and closure | Ranked risk register, top-three RMMM and handover | Packaged. Pilot readiness open. |

Handover the ZIP, central sources and evidence inventory to the academic reviewer. A future pilot owner should retain the SRS and rule IDs, confirm eligibility and location policy, update the risk and assumptions registers, then run the product and operational acceptance procedures. The mentor would review the scope and adoption measurement method before a pilot. Open items include a real stakeholder workshop, institutional verification acceptance, product integration, monitoring, and approval of pilot procedures and costs. Academic submission does not record stakeholder acceptance, grant disbursement, production operation or achieved adoption.



## 5. Lessons learned

### Planning insights

A feasible elapsed schedule needs resource ownership and dependency logic together. In the proposed baseline, T05 and T07 initially competed for Student C. Sequencing them raises the finish from day 28 to day 31 without adding effort. Keep the resource conflict visible in future schedule reviews and use the post-closure headroom only when a change is assessed.

MVP boundaries should map directly to estimates and verifiable user outcomes. The project retains all supplied PERT rows even when chat and payments are deferred. Fixed enquiries and in-person settlement meet narrower handover needs, with unresolved service policy made explicit. A first-semester adoption count should be designed around stable identifiers and event semantics before the pilot collects data.

Stakeholder input would test the proposed affordability limits, acceptable evidence of campus eligibility and handling of no-shows. A classroom workshop simulation helps frame the questions. Real workshop records would allow the team to revise and confirm the baseline.

### Local verification reflections

Testing the exact upper price bound exposed the deliberately introduced comparison error. Boundary neighbors, nominal values and malformed inputs help distinguish a range defect from a parsing defect. Sharing the same rule and transition IDs across evidence lets reviewers trace a failure to the specification.

The local duplicate reservation case demonstrates sequential state handling. Storage-level race behavior needs two concurrent clients and an actual transactional store. Separating these evidence levels preserves the meaning of the passing harness and identifies the next test obligation.

Two confirmations make recorded handover more reliable and still carry a no-show and reporting risk. A later pilot can measure both distinct completion and avoidable cancellations to inform a policy review. The academic run supplies no pilot observations.
