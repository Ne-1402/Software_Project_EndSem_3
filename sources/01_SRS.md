# Software Requirements Specification

Arnesh Munj, Roll No. 150096725034
Semester III End-Semester Project
Software Engineering & Project Management
B.Tech CSE 2025–29, ITM Skills University


## 1. Introduction

ThriftKart is a proposed campus web marketplace for second-hand textbooks. The case states that students spend ₹6,500 per year on textbooks, most used for one semester. The marketplace supports resale between campus students and handover on campus. This SRS defines the planning baseline for buyers, sellers, moderators, the incubator mentor, student developers and testers.

The semester business targets are 500 listings and 150 completed exchanges. FR-10 defines the counting method. The authoritative case is Case Study 72 in *ThriftKart Codex Master Prompt*, §1. Sections 1–5 follow an IEEE 830-style organization.

MVP means minimum viable product. A listing is an offer for one physical book copy. A reservation temporarily assigns that offer to one buyer. An exchange records dual confirmation of handover. MoSCoW means Must, Should, Could and Won’t this release. A Could item is an optional candidate. No FR is assigned Could in this baseline because the remaining functionality is already classified as Should or deferred.

## 2. Overall description

### 2.1 Product perspective and functions

Use a responsive browser application, a server-side domain layer and transactional storage. Campus account verification depends on an available institutional identity assertion or equivalent authorized verification workflow. Student access is campus-limited. The exact institutional interface and approved meeting locations remain confirmation items under A-03.

Sellers submit books to a queue and receive moderator decisions. Buyers browse Active listings, send a fixed-choice enquiry and reserve one book at a time per listing. Participants select a campus meeting point, agree a time and confirm an exchange. Moderators manage eligibility enforcement and listing decisions. The mentor reviews aggregate outcomes through a role-restricted export.

Real-time chat, checkout, shipping, returns and automated payment verification are outside the MVP. Participants settle payment at handover. The system records the agreed listing price and confirmation of exchange without accessing card, bank or payment credentials. The listing price remains fixed throughout an active reservation.

### 2.2 Operating constraints and dependencies

The team has four students at up to three productive hours per weekday, with no activity during exam Weeks 9–10. The funding ceiling is ₹150,000. A-01 through A-07 in the workbook distinguish design decisions and assumptions from facts. Campus verification, campus location policy, pilot privacy controls and NFR acceptance targets require confirmation.

## 3. Specific requirements

### 3.1 External interfaces and data

The web interface provides a student session, listing editor with field-specific errors, catalogue filters, private enquiry and reservation views, a moderator queue and an adoption export. Server routes authenticate and authorize independently of hidden UI controls. An external identity adapter validates trusted campus assertions and returns an internal account ID and roles. Storage uses transactions for state change, one live reservation, the one-exchange key and accompanying audit events. Expected error categories are invalid input, unauthenticated, forbidden, record unavailable and conflicting state. Unauthorized responses disclose no participant details.

The structured enquiry uses two topics (condition and availability) and fixed replies (confirmed, needs clarification or unavailable). No free-text profile contact is published. Handover views expose the approved location and time only to participants and authorized reviewers. Proposed policy retains enquiry details for 30 days after closure of the listing, then removes them barring an active review. An audit record retains a minimal identifier and event data for the proposed pilot term under A-03.

| Entity | Key fields | Rule and interpretation |
| --- | --- | --- |
| Account | id, role set, eligibility, verification timestamp | Institution adapter supplies verified status. Keep role data private. |
| BookDetails | title, author, edition, ISBN | Owned value object. BR-03 limits. |
| Listing | id, owner ID, BookDetails, pricePaise, condition, state, firstPublishedAt | ID immutable across edits. Paise integer. |
| ModerationCase | id, listing ID, reviewer ID, action, reason, timestamp | Link decision and audit event. |
| Enquiry | id, listing ID, buyer ID, seller ID, topic, fixed response, timestamp | Visibility and retention per BR-09. |
| Reservation | id, listing ID, buyer ID, accepted campus plan, confirmer set, status | One live record per listing with historical cancellations retained. |
| Sale | ID, reservation ID, completion timestamp | Unique per reservation. No payment verification data. |
| AuditEvent | id, entity ID, actor ID, action, previous/current state, time | Append alongside successful review decisions. |
| Adoption export | semester window, listing count, completed exchange count, generated time | Aggregate only. |

### 3.2 Authorization matrix

Student roles can overlap. Ownership and participation checks depend on the resource, even when the person holds a verified student session. A moderator uses dedicated role permissions. The reporting role can export aggregate results.

| Action | Guest | Buyer | Seller | Moderator | Mentor |
| --- | --- | --- | --- | --- | --- |
| Verify account | Yes | Eligible assertion | Eligible assertion | Role session | Role session |
| Search Active | No | Yes | Yes | As student | No |
| Submit/edit/withdraw | No | No | Owned only | No | No |
| Review pending | No | No | No | Moderate | No |
| Enquiry / private meeting | No | Participant | Participant | Authorized abuse review | No |
| Reserve | No | Active, non-owner | As non-owner buyer | No | No |
| Cancel / confirm | No | Participant | Participant | No | No |
| Export counts | No | No | No | Report role | Report role |

### 3.3 Business rules

| ID | Rule | Statement |
| --- | --- | --- |
| BR-01 | Price | Use text with ASCII digits, optional leading minus, and optional decimal point followed by one or two digits. Leading zeros are allowed. Reject empty, whitespace, signs other than minus, separators, exponent notation and excess precision. Convert to integer paise. Accept ₹1.00 through ₹5,000.00 inclusive. |
| BR-02 | Condition | Require an integer 1–5. 1 = heavily worn but usable, 2 = worn, 3 = fair, 4 = good, 5 = like new. Reject strings, booleans and fractional values at the domain boundary. |
| BR-03 | Listing data | Require title (1–120), author (1–100), edition (1–40) after trimming, price and condition. Optional ISBN is exactly 10 or 13 digits when present. No checksum validation in baseline. |
| BR-04 | Moderation | Only an authorized moderator may decide PendingReview. Approve permitted physical textbooks. Reject disclosed prohibited items (counterfeit copies, pirated editions, and non-textbook items) with reason. A prohibited item takes precedence over requested approval. Record previous state, new state, reviewer and reason for rejection. |
| BR-05 | Eligibility and ownership | Require verified student sessions for seller and buyer actions. Only the owner may edit, submit, or withdraw a listing. Moderation and reporting are role-restricted. |
| BR-06 | Reservation uniqueness | Only a verified non-owner may reserve an Active listing. Enforce one live reservation per listing atomically. Historical canceled reservations can coexist. MVP uses explicit cancellation with no automatic expiry. |
| BR-07 | Cancellation and withdrawal | Either participant can cancel before completion, including after the first confirmation. Return to Active and clear confirmations. Owner can withdraw Draft, PendingReview, Rejected or Active. Reserved listings must be canceled before withdrawal. |
| BR-08 | Completion | Require an accepted campus plan whose meeting time has arrived and confirmation from both original participants. Reject outsiders and prevent repeat effects. One exchange per reservation. Completion records handover only. |
| BR-09 | Enquiry privacy | Allow fixed topics and fixed responses. Show them only to participants and an authorized moderator when reviewing abuse. Do not publish personal contact data. |
| BR-10 | Counting | Count a listing by first Active event timestamp and listing ID, and an exchange by completion timestamp and exchange ID, within a half-open first-semester reporting window. Exclude demo/test records and administrative invalidations. |

### 3.4 Functional requirements

### FR-01  Verify campus account

The system shall verify a campus account before allowing marketplace member actions.

**Actor** Buyer, seller. **Trigger** Sign-in. **Preconditions** Campus account and provider assertion.

**Alternate behavior** Reject failed, missing or expired assertions without granting a session.

**Postcondition** Verified session or denied request.

**Priority** Must. **Use case** UC-01.

**Acceptance** Valid assertion grants member privileges. Invalid assertion grants none.

**Test IDs** SC-01 WEB-01.

### FR-02  Create and submit listing

The system shall validate the listing fields, price and condition and submit valid drafts for review.

**Actor** Seller. **Trigger** Submit book listing. **Preconditions** Verified owner of draft.

**Alternate behavior** Return field errors and preserve Draft when validation fails.

**Postcondition** Valid draft becomes PendingReview.

**Priority** Must. **Use case** UC-02.

**Acceptance** Every required field and rule passes before the queue entry is created.

**Test IDs** P01 P02 P03 P04 P05 P06 P07 P08 P09 P10 P11 P12 P13 P14 P15 C01 C02 C03 C04 C05 C06 C07 C08 C09 C10 TX-01 TX-02 TX-03 TX-04 SC-02 WEB-02.

### FR-03  Search available books

The system shall search Active listings by title or ISBN and apply price and condition filters.

**Actor** Buyer. **Trigger** Run search. **Preconditions** Verified campus session.

**Alternate behavior** Return an empty result when no Active listing qualifies. Reject malformed filters.

**Postcondition** Paginated matching results retain filter values.

**Priority** Must. **Use case** UC-03.

**Acceptance** Only matching Active records are returned with stable order by listing ID.

**Test IDs** WEB-03.

### FR-04  Moderate listings

The system shall queue submissions, publish approved permitted listings and retain reasons for rejection.

**Actor** Moderator. **Trigger** Open or decide pending case. **Preconditions** Authorized moderator, listing PendingReview.

**Alternate behavior** Prohibited listings cannot be approved. Missing rejection reason or invalid review leaves the status unchanged.

**Postcondition** Active or Rejected plus audit event on successful decision.

**Priority** Must. **Use case** UC-04.

**Acceptance** Apply moderation decision rules MD-1 through MD-7.

**Test IDs** M01 M02 M03 M04 M05 M06 M07 M08 M09 M10 SC-15 WEB-04.

### FR-05  Edit, resubmit or withdraw

The system shall permit owner edits in Draft, Rejected and Active, and withdrawals in eligible states.

**Actor** Seller. **Trigger** Edit or withdraw own listing. **Preconditions** Verified owner and allowed lifecycle state.

**Alternate behavior** Block other users, PendingReview edits, and edits or withdrawals while Reserved or terminal.

**Postcondition** Edit sets Draft and hides prior publication. Withdrawal becomes terminal.

**Priority** Must. **Use case** UC-05.

**Acceptance** A rejected listing can be resubmitted with its original ID. Active edits return to review via Draft.

**Test IDs** SC-03 SC-04 SC-05 SC-12 SC-16 WEB-05.

### FR-06  Reserve a book

The system shall establish one live reservation for an Active listing.

**Actor** Buyer. **Trigger** Reserve an Active book. **Preconditions** Verified non-owner buyer.

**Alternate behavior** Deny ineligible, own-listing, duplicate or concurrent second reservation.

**Postcondition** One reservation is recorded and listing becomes Reserved atomically.

**Priority** Must. **Use case** UC-06.

**Acceptance** Two parallel attempts yield one successful reservation and one conflict in the product.

**Test IDs** SC-06 SC-07 SC-08 WEB-06.

### FR-07  Send structured enquiry

The system shall relay a fixed-topic enquiry and fixed-choice seller response through private participant views.

**Actor** Buyer, seller. **Trigger** Ask about a book or reply. **Preconditions** Verified buyer and owner seller. Listing Active at enquiry creation.

**Alternate behavior** Reject unauthorized recipients and stale listing requests.

**Postcondition** Enquiry and optional response visible only to its participants and authorized review.

**Priority** Should. **Use case** UC-07.

**Acceptance** Buyer submits a fixed condition or availability topic. Seller responds with fixed choices. Outsiders see neither.

**Test IDs** WEB-07.

### FR-08  Coordinate campus handover

The system shall let the participants agree to a campus location and meeting time and cancel a live reservation.

**Actor** Buyer, seller. **Trigger** Propose or accept meeting. **Preconditions** Participants on live reservation.

**Alternate behavior** Reject outsider changes and invalid locations or past times.

**Postcondition** Accepted plan is private. A valid cancellation reactivates the listing and clears confirmations.

**Priority** Must. **Use case** UC-08.

**Acceptance** Participants can cancel prior to completion and a fresh reservation can follow.

**Test IDs** SC-09 SC-10 WEB-08.

### FR-09  Record completion

The system shall record one completed exchange after both participants confirm the handover.

**Actor** Buyer, seller. **Trigger** Confirm after handover. **Preconditions** Live reservation and accepted past or current campus plan.

**Alternate behavior** Reject outsiders, premature confirmations and duplicate confirmation effects.

**Postcondition** Sold with one exchange ID for the reservation.

**Priority** Must. **Use case** UC-09.

**Acceptance** Two distinct confirmations create one exchange record. Replays add none.

**Test IDs** SC-11 SC-13 SC-14 WEB-09.

### FR-10  Measure adoption

The system shall export aggregate counts of distinct first-published listing IDs and completed exchange IDs for the semester.

**Actor** Mentor, moderator. **Trigger** Request reporting period. **Preconditions** Authorized reporting role and defined semester window.

**Alternate behavior** Reject unauthorized requests or invalid time intervals.

**Postcondition** Timestamped aggregate contains no personal identifiers.

**Priority** Should. **Use case** UC-10.

**Acceptance** Repeated publication and repeated completion events do not inflate the counts.

**Test IDs** WEB-10.

### FR-11  Exchange real-time chat messages

The future release shall relay ordered chat messages to the conversation participants.

**Actor** Buyer, seller. **Trigger** Open chat. **Preconditions** Eligible participants with an allowed listing context.

**Alternate behavior** Deny outsiders and deduplicate retries.

**Postcondition** One message per idempotency key.

**Priority** Won’t this release. **Use case** UC-11.

**Acceptance** Verify participant-only delivery, order and retry behavior if approved for delivery.

**Test IDs** DEF-11.

### FR-12  Process in-app payment

The future release shall track provider-confirmed payment status through a payment adapter.

**Actor** Buyer. **Trigger** Choose future in-app checkout. **Preconditions** Active participant reservation and enabled payment provider.

**Alternate behavior** Keep failed or pending attempts distinct from completed payment and ignore duplicate events.

**Postcondition** Payment status is recorded separately from shipment-free handover completion.

**Priority** Won’t this release. **Use case** UC-12.

**Acceptance** Successful, failed and repeated provider events produce one valid payment record with correct status.

**Test IDs** DEF-12.


### 3.5 Non-functional requirements

The following are proposed thresholds under A-03. Product verification is planned. Local rule checks provide supporting evidence for specific business rules.

### NFR-01  Trust and safety

**Target** Every published listing has an approval audit record. Every rejection has a reason.

**Verification** Seed 30 submitted listings in staging including 10 prohibited and 10 discretionary rejections. Attempt bypass and export matching status/audit records. Include admin API.

**Threshold** 30/30 match policy. Zero bypasses and zero missing required records.

**Priority** Must. **Test ID** NV-01. **Status** Planned product verification.

### NFR-02  Security and privacy

**Target** No unauthorized participant or moderator endpoint disclosure. Aggregate reports contain no account IDs.

**Verification** Exercise 24 anonymous, outsider, wrong-role and revoked-session API attempts plus five aggregate exports. Inspect status and payload.

**Threshold** 24/24 attempts denied without restricted payload. 5/5 exports contain only aggregates.

**Priority** Must. **Test ID** NV-02. **Status** Planned product verification.

### NFR-03  Usability

**Target** A first-time seller can submit a permitted textbook in three minutes.

**Verification** Observe 10 consenting campus users using a phone browser with a verified session and prepared book data. Time from listing form open to confirmation. No coaching.

**Threshold** At least 8/10 complete within 180 seconds.

**Priority** Should. **Test ID** NV-03. **Status** Planned product verification.

### NFR-04  Accessibility

**Target** Core seller and buyer journeys work with keyboard only and normal text contrast is at least 4.5:1.

**Verification** Run four journeys (sign-in, submit, search, reserve) on one current desktop browser and measure foreground/background contrast on all journey screens.

**Threshold** 4/4 journeys complete without traps and 100% of normal text samples meet 4.5:1.

**Priority** Must. **Test ID** NV-04. **Status** Planned product verification.

### NFR-05  Availability

**Target** At least 99.0% successful synthetic readiness checks during a 30-day pilot.

**Verification** Probe sign-in readiness and catalogue every 5 minutes from two locations. A sample succeeds when both probes pass within 5 seconds. Exclude only independently confirmed probe outages. Count maintenance.

**Threshold** At least 99.0% of valid paired samples pass and at least 95% of scheduled pairs are valid.

**Priority** Should. **Test ID** NV-05. **Status** Planned product verification.

### NFR-06  Performance and capacity

**Target** Search response p95 ≤ 1 second under the stated staging load.

**Verification** Seed 1,000 Active listings and 500 non-Active listings. Run 20 concurrent clients at one mixed-filter search per second each for 10 minutes after a 2-minute warm-up. Include network roundtrip from same region.

**Threshold** p95 ≤ 1,000 ms and HTTP error rate under 1%.

**Priority** Should. **Test ID** NV-06. **Status** Planned product verification.

### NFR-07  Recovery

**Target** Recover within 4 hours with at most 24 hours of data loss.

**Verification** Restore latest daily backup into isolated staging twice from interruption start. Compare restore timestamp and sample 20 record relationships per run.

**Threshold** 2/2 within RTO and RPO. 40/40 associations intact.

**Priority** Must. **Test ID** NV-07. **Status** Planned product verification.

### NFR-08  Maintainability

**Target** Every central business rule has an automated regression in the product build.

**Verification** Compare product CI rule coverage with the 10 BR IDs after every candidate build. Verify a deliberately failing rule check blocks promotion.

**Threshold** 10/10 have a passing automated case and one injected regression blocks promotion.

**Priority** Should. **Test ID** NV-08. **Status** Planned product verification.


## 4. Acceptance and verification

A baseline may move toward pilot readiness after every Must requirement has reproducible product-level acceptance evidence, required operational approvals are resolved, and privacy and recovery gates pass. Should items require review against remaining capacity and explicit disposition. Deferred features require their own acceptance after scope approval on a later release. Section 3 of the Test Plan defines detailed case and rule procedures. Local reference execution supports rule review and leaves web, identity, persistence, concurrency, usability and operational service checks open.

For FR-10, set the first-semester start and end once for the report and query verified persisted timestamps. Repeated republishing uses the same listing ID and first publish timestamp. Each completed exchange has one immutable ID tied to a unique reservation. Report the two counts separately, retain query criteria, and exclude test and invalidated records. An exchange count is an adoption measure of recorded campus handovers. Payment movement is outside the measurement.

### 4.1 Prioritization summary

| Priority | Functional | Non-functional |
| --- | --- | --- |
| Must | FR-01, FR-02, FR-03, FR-04, FR-05, FR-06, FR-08, FR-09 | NFR-01, NFR-02, NFR-04, NFR-07 |
| Should | FR-07, FR-10 | NFR-03, NFR-05, NFR-06, NFR-08 |
| Could | — | — |
| Won’t this release | FR-11, FR-12 | — |

### 4.2 Requirements traceability

| Requirement | Priority | Scope | Use case | Design | Test IDs |
| --- | --- | --- | --- | --- | --- |
| FR-01 | Must | MVP | UC-01 | Account.verify | SC-01 WEB-01 |
| FR-02 | Must | MVP | UC-02 | Listing.submit | P01 P02 P03 P04 P05 P06 P07 P08 P09 P10 P11 P12 P13 P14 P15 C01 C02 C03 C04 C05 C06 C07 C08 C09 C10 TX-01 TX-02 TX-03 TX-04 SC-02 WEB-02 |
| FR-03 | Must | MVP | UC-03 | Catalogue.search | WEB-03 |
| FR-04 | Must | MVP | UC-04 | ModerationCase.decide | M01 M02 M03 M04 M05 M06 M07 M08 M09 M10 SC-15 WEB-04 |
| FR-05 | Must | MVP | UC-05 | Listing.edit / withdraw | SC-03 SC-04 SC-05 SC-12 SC-16 WEB-05 |
| FR-06 | Must | MVP | UC-06 | Reservation.reserve | SC-06 SC-07 SC-08 WEB-06 |
| FR-07 | Should | MVP | UC-07 | Enquiry.send / respond | WEB-07 |
| FR-08 | Must | MVP | UC-08 | Reservation.plan / cancel | SC-09 SC-10 WEB-08 |
| FR-09 | Must | MVP | UC-09 | Reservation.confirm / Sale.record | SC-11 SC-13 SC-14 WEB-09 |
| FR-10 | Should | MVP | UC-10 | Reporting.adoption | WEB-10 |
| FR-11 | Won’t this release | Deferred | UC-11 | Future conversation service | DEF-11 |
| FR-12 | Won’t this release | Deferred | UC-12 | Future PaymentPort | DEF-12 |
| NFR-01 | Must | Product verification planned | — | ModerationCase / AuditEvent | NV-01 |
| NFR-02 | Must | Product verification planned | — | Account / access policy / Reporting | NV-02 |
| NFR-03 | Should | Product verification planned | — | Listing form | NV-03 |
| NFR-04 | Must | Product verification planned | — | Web interface | NV-04 |
| NFR-05 | Should | Product verification planned | — | Runtime / monitoring | NV-05 |
| NFR-06 | Should | Product verification planned | — | Catalogue / indexed storage | NV-06 |
| NFR-07 | Must | Product verification planned | — | Managed store and backup | NV-07 |
| NFR-08 | Should | Product verification planned | — | Domain services / CI | NV-08 |

## 5. Elicitation record

### 5.1 Document analysis

The case establishes expensive short-use textbooks, a four-student team, campus handover, semester adoption targets and a plan-before-coding constraint. The preliminary mapping is seller listing and decision feedback (FR-02/05), buyer discovery and handover (FR-03/06/08/09), moderator enforcement (FR-04), and mentor oversight (FR-10). Verification and affordability rules remain proposed design decisions.

### 5.2 Workshop agenda and questions

Plan a 45-minute session. Use five minutes for scope and consent, ten for seller and buyer journeys, ten for moderation and dispute scenarios, ten for mentor priorities and constraints, and ten for decisions and unresolved items.

- Seller. Which book attributes and rating examples are practical? When should an edit require review? What reasons would make a rejection actionable?
- Buyer. How do you distinguish editions? What is enough contact to arrange handover? What should happen after a missed meeting?
- Moderator. Which book categories are prohibited? What reason codes and audit fields are required? What queue age is manageable during coursework?
- Mentor. Which scopes fit the grant and exam dates? Which counts represent adoption? Which pilot gates need review before launch?

Elicitation template fields are role, scenario, need, rationale, policy constraints, priority, proposed FR or BR ID, acceptance evidence, follow-up owner and disposition. Use the template at a real session and retain its records after consent.

### 5.3 Simulated workshop record

SIMULATED academic exercise. The entries are hypotheses for validation.

| Role | Proposed need | Mapping | Follow-up |
|---|---|---|---|
| Seller | Predictable fields and a clear revision route for rejected books | FR-02, FR-05 | Confirm edition examples and required reasons |
| Buyer | Filter by price and edition context, reserve once and arrange a campus meeting | FR-03, FR-06, FR-08 | Confirm locations and no-show handling |
| Moderator | Pre-publication checks with reasoned rejection | FR-04, NFR-01 | Confirm the prohibited-item policy and queue capacity |
| Mentor | Prioritize a campus pilot and review distinct adoption counts | FR-10, A-04 | Confirm target definitions and scope tradeoffs |
