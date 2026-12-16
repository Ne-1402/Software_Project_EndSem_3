# UML Design Package

Arnesh Munj, Roll No. 150096725034
Semester III End-Semester Project
Software Engineering & Project Management
B.Tech CSE 2025–29, ITM Skills University


## 1. Design scope and notation

The diagrams model the proposed web marketplace. Lifelines and class operations describe design interfaces. The local QA reference executes a subset of the domain rules. The transition register is generated from the same source as the state diagram.

Use-case associations indicate actor participation. Campus verification is a precondition on protected actions, so those use cases do not include a repeated sign-in flow. Structured enquiry and reservation are independent user goals with different outcomes. The shaded group identifies deferred use cases.

![Figure U01. Student, moderator and mentor use cases](../diagrams/U01_Use_Cases.svg)


![Figure U02. Domain class model and multiplicities](../diagrams/U02_Class.svg)


## 2. Interaction and activity views

Submission first validates fields and ownership, then persists a pending listing. Moderation publishes or rejects it in a subsequent action with its own guard. The seller can correct invalid input or revise a rejected listing via Draft. The reservation and completion sequence relies on atomic writes for conflict handling and repeat safety. Campus handover and payment occur in person between the accepted plan and the confirmations.

![Figure U03. Submit and moderate a listing](../diagrams/U03_List_a_Book.svg)


![Figure U04. Reservation, handover and completion sequence](../diagrams/U04_Complete_a_Sale.svg)


![Figure U05. Seller and moderator swimlanes](../diagrams/U05_Listing_Activity.svg)


![Figure U06. Reservation and handover activity](../diagrams/U06_Purchase_Activity.svg)


## 3. Listing state machine

A canceled reservation retains its history and resets confirmations. Edits to Active or Rejected listings return the same listing ID to Draft. Draft, PendingReview, Rejected and Active records can be withdrawn. Sold and Withdrawn persist as terminal state values. UML final nodes end behavioral observation of the lifecycle.

![Figure U07. Listing lifecycle](../diagrams/U07_Listing_State.svg)


| From | Event | To | Guard or effect |
| --- | --- | --- | --- |
| Initial | create | Draft | verified seller |
| Draft | edit | Draft | verified owner |
| Draft | submit | PendingReview | verified owner and valid fields |
| PendingReview | approve | Active | moderator and no policy violation |
| PendingReview | reject | Rejected | moderator and reason recorded |
| Rejected | edit | Draft | verified owner |
| Active | edit | Draft | verified owner |
| Active | reserve | Reserved | eligible non-owner and no live reservation |
| Reserved | cancel | Active | reservation buyer or seller |
| Reserved | confirm | Reserved | first confirmation by a participant |
| Reserved | complete | Sold | second distinct participant confirms |
| Draft | withdraw | Withdrawn | verified owner |
| PendingReview | withdraw | Withdrawn | verified owner |
| Rejected | withdraw | Withdrawn | verified owner |
| Active | withdraw | Withdrawn | verified owner |
| Sold | finalize | Final | retain Sold record |
| Withdrawn | finalize | Final | retain Withdrawn record |

## 4. Cohesion and coupling

Catalogue owns item fields, visibility, search and seller edits. Moderation owns policy decisions, reasons and audit records, and invokes the listing transition contract. Exchange owns reservation uniqueness, planning, cancellation, both confirmations and the one-exchange constraint. Reporting consumes identifier-based event projections. It neither changes source records nor needs private enquiry contents.

The listing module can validate and publish offers independently of payment. The MVP has no payment adapter dependency. A future billing module would depend on an opaque reservation identifier and an immutable price snapshot. A provider adapter would implement PaymentPort, verify provider events and persist payment state in billing. Exchange would consume that status only if a later product decision adds a payment-related gate. There is no provider SDK or provider-specific state in Listing or its validity rules.

BookDetails is a composed value object because it belongs to exactly one listing and shares that listing’s lifecycle. ModerationCase, Reservation and Sale retain independent identifiers for audit and history. A listing may accumulate multiple past reservations and reviews. Only one reservation may be live, and each reservation yields at most one sale.

## 5. Cross-diagram consistency

| Actors / view | Use cases | Classes or service | Operations / diagrams | Requirements | Tests |
| --- | --- | --- | --- | --- | --- |
| Seller / U01 | UC-02, UC-05 | Listing, BookDetails | submit, edit, withdraw / U03 U05 U07 | FR-02, FR-05 | SC-02–05, SC-12, SC-16 |
| Moderator / U01 | UC-04 | ModerationCase, AuditEvent | decide / U03 U05 U07 | FR-04, NFR-01 | M01–M10, SC-15, NV-01 |
| Buyer / U01 | UC-03, UC-06 | Catalogue, Reservation | search, reserve / U04 U06 U07 | FR-03, FR-06 | WEB-03, SC-06–08, WEB-06 |
| Both students / U01 | UC-08, UC-09 | Reservation, Sale | plan, cancel, confirm / U04 U06 U07 | FR-08, FR-09 | SC-09–11, SC-13–14, WEB-08–09 |
| Both students / U01 | UC-01, UC-07 | Account, Enquiry | verify, send, respond / U02 | FR-01, FR-07 | WEB-01, WEB-07 |
| Moderator, mentor / U01 | UC-10 | Reporting, AuditEvent, Sale | adoption / §4 projection | FR-10 | WEB-10 |
| Future via U01 | UC-11, UC-12 | Conversation service, PaymentPort | Later project interfaces / §4 | FR-11, FR-12 | DEF-11, DEF-12 |
