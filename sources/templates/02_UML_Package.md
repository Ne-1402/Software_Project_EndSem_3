# UML Design Package

## 1. Design scope and notation

The diagrams model the proposed web marketplace. Lifelines and class operations describe design interfaces. The local QA reference executes a subset of the domain rules. The transition register is generated from the same source as the state diagram.

Use-case associations indicate actor participation. Campus verification is a precondition on protected actions, so those use cases do not include a repeated sign-in flow. Structured enquiry and reservation are independent user goals with different outcomes. The shaded group identifies deferred use cases.

{{U01_Use_Cases}}

{{U02_Class}}

## 2. Interaction and activity views

Submission first validates fields and ownership, then persists a pending listing. Moderation publishes or rejects it in a subsequent action with its own guard. The seller can correct invalid input or revise a rejected listing via Draft. The reservation and completion sequence relies on atomic writes for conflict handling and repeat safety. Campus handover and payment occur in person between the accepted plan and the confirmations.

{{U03_List_a_Book}}

{{U04_Complete_a_Sale}}

{{U05_Listing_Activity}}

{{U06_Purchase_Activity}}

## 3. Listing state machine

A canceled reservation retains its history and resets confirmations. Edits to Active or Rejected listings return the same listing ID to Draft. Draft, PendingReview, Rejected and Active records can be withdrawn. Sold and Withdrawn persist as terminal state values. UML final nodes end behavioral observation of the lifecycle.

{{U07_Listing_State}}

{{transitions}}

## 4. Cohesion and coupling

Catalogue owns item fields, visibility, search and seller edits. Moderation owns policy decisions, reasons and audit records, and invokes the listing transition contract. Exchange owns reservation uniqueness, planning, cancellation, both confirmations and the one-exchange constraint. Reporting consumes identifier-based event projections. It neither changes source records nor needs private enquiry contents.

The listing module can validate and publish offers independently of payment. The MVP has no payment adapter dependency. A future billing module would depend on an opaque reservation identifier and an immutable price snapshot. A provider adapter would implement PaymentPort, verify provider events and persist payment state in billing. Exchange would consume that status only if a later product decision adds a payment-related gate. There is no provider SDK or provider-specific state in Listing or its validity rules.

BookDetails is a composed value object because it belongs to exactly one listing and shares that listing’s lifecycle. ModerationCase, Reservation and Sale retain independent identifiers for audit and history. A listing may accumulate multiple past reservations and reviews. Only one reservation may be live, and each reservation yields at most one sale.

## 5. Cross-diagram consistency

{{design_trace}}
