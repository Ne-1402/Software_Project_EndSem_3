# Software Requirements Specification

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

{{data_dictionary}}

### 3.2 Authorization matrix

Student roles can overlap. Ownership and participation checks depend on the resource, even when the person holds a verified student session. A moderator uses dedicated role permissions. The reporting role can export aggregate results.

{{authorization}}

### 3.3 Business rules

{{business}}

### 3.4 Functional requirements

{{functional}}

### 3.5 Non-functional requirements

The following are proposed thresholds under A-03. Product verification is planned. Local rule checks provide supporting evidence for specific business rules.

{{nonfunctional}}

## 4. Acceptance and verification

A baseline may move toward pilot readiness after every Must requirement has reproducible product-level acceptance evidence, required operational approvals are resolved, and privacy and recovery gates pass. Should items require review against remaining capacity and explicit disposition. Deferred features require their own acceptance after scope approval on a later release. Section 3 of the Test Plan defines detailed case and rule procedures. Local reference execution supports rule review and leaves web, identity, persistence, concurrency, usability and operational service checks open.

For FR-10, set the first-semester start and end once for the report and query verified persisted timestamps. Repeated republishing uses the same listing ID and first publish timestamp. Each completed exchange has one immutable ID tied to a unique reservation. Report the two counts separately, retain query criteria, and exclude test and invalidated records. An exchange count is an adoption measure of recorded campus handovers. Payment movement is outside the measurement.

### 4.1 Prioritization summary

{{moscow}}

### 4.2 Requirements traceability

{{trace_print}}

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
