"""Authoritative planning and design inputs."""
IDENTITY = ('Arnesh Munj', '150096725034', 'Semester III End-Semester Project',
            'Software Engineering & Project Management', 'B.Tech CSE 2025–29, ITM Skills University')
PERT = [
    ('Listing and search', 4, 6, 12, 'Retained', 'T04'),
    ('Chat between buyer and seller', 3, 5, 10, 'Deferred', ''),
    ('Payments', 3, 4, 9, 'Deferred', ''),
    ('Admin moderation', 2, 3, 6, 'Retained', 'T05'),
    ('Testing', 3, 4, 7, 'Retained', 'T09'),
]
CAPACITY = (4, 3, 5, 6)
EXAMS = (9, 10)
GRANT = 150000
PRICE_MIN = 100
PRICE_MAX = 500000
CONDITION_MIN = 1
CONDITION_MAX = 5
TRANSITIONS = [
    ('Initial','create','Draft','verified seller'),
    ('Draft','edit','Draft','verified owner'),
    ('Draft','submit','PendingReview','verified owner and valid fields'),
    ('PendingReview','approve','Active','moderator and no policy violation'),
    ('PendingReview','reject','Rejected','moderator and reason recorded'),
    ('Rejected','edit','Draft','verified owner'),
    ('Active','edit','Draft','verified owner'),
    ('Active','reserve','Reserved','eligible non-owner and no live reservation'),
    ('Reserved','cancel','Active','reservation buyer or seller'),
    ('Reserved','confirm','Reserved','first confirmation by a participant'),
    ('Reserved','complete','Sold','second distinct participant confirms'),
    ('Draft','withdraw','Withdrawn','verified owner'),
    ('PendingReview','withdraw','Withdrawn','verified owner'),
    ('Rejected','withdraw','Withdrawn','verified owner'),
    ('Active','withdraw','Withdrawn','verified owner'),
    ('Sold','finalize','Final','retain Sold record'),
    ('Withdrawn','finalize','Final','retain Withdrawn record'),
]
# ID, scope, predecessors, elapsed weekdays, student: daily hours, leveled start index, exit evidence
TASKS = [
 ('T01','Requirements and baseline plan','',4,{'A':2.5},0,'Case analysis, workshop design, SRS and plan baseline'),
 ('M1','Requirements baseline','T01',0,{},4,'Baseline recorded at end of preceding work block'),
 ('T02','Architecture and UML','M1',4,{'B':3},4,'Diagrams and interfaces reviewed for lifecycle consistency'),
 ('T03','Test design and risk planning','M1',3,{'A':3},4,'Decision coverage and risk responses reviewed'),
 ('M2','Design baseline','T02 T03',0,{},8,'Design and QA baselines ready'),
 ('T04','Listing and search','M2',8,{'A':2.5,'B':2.5},8,'Listing validation, visibility and search demonstration'),
 ('T05','Admin moderation','M2',7,{'C':20/7},8,'Queue, decision reasons and audit checks'),
 ('T06','Campus eligibility','M2',4,{'D':3},8,'Eligibility and role contract verified'),
 ('T07','Structured enquiry','T06',4,{'C':3},15,'Private request and fixed response verified'),
 ('T08','Reservation, completion and integration','T04 T05 T07',5,{'D':3},19,'Exchange flow, aggregate export and interfaces integrated'),
 ('M3','Integrated candidate','T08',0,{},24,'Integrated candidate ready for QA'),
 ('T09','Testing','M3',5,{'B':2.6,'D':2.6},24,'Candidate test report and regression disposition'),
 ('T10','Operational documentation','M3',4,{'A':3},24,'Runbook, ownership and handover materials'),
 ('T11','Closure and contingency review','T09 T10',2,{'C':3},29,'Evidence inventory, open risks and closure note'),
 ('M4','Closure readiness','T11',0,{},31,'Handover package ready for acceptance review'),
]
BUDGET = [
 ('Pilot hosting and backups',12000,'Proposed six-month allowance for managed hosting and recoverable backups'),
 ('Campus communications',4000,'Proposed allowance for posters and onboarding materials'),
 ('Handover pilot logistics',3000,'Proposed allowance for signs and meeting-point materials'),
 ('Operational reserve',6000,'Release only after a documented change or incident review'),
]
# ID, provenance, decision or input, confirmation/evidence.
REGISTER = [
 ('F-01','Case fact','₹6,500 average annual textbook spend and mostly single-semester use','Case statement §1'),
 ('F-02','Case fact','Four founders, ₹150,000 ceiling, exams in nine weeks','Case statement §1'),
 ('F-03','Case fact','Five supplied estimates and availability including Weeks 9–10 blackout','Inputs tab and Project Plan §3'),
 ('F-04','Case fact','500 listings and 150 transactions in first semester','Case statement §1'),
 ('D-01','Derived','24.5 person-days, 147 person-hours, 60 hours/week, 2.45 pooled weeks','PERT and Capacity tabs'),
 ('D-02','Derived','CPM and resource schedule use weekday boundaries and task allocations','CPM and Resources tabs'),
 ('A-01','Proposed assumption','Prices from ₹1.00 to ₹5,000.00 at ₹0.01 increments. Condition 1–5','Confirm affordability range and rating descriptions'),
 ('A-02','Proposed assumption','Exact staff allocations, task durations and unsupplied scope effort','Confirm skills, term availability and task split'),
 ('A-03','Proposed assumption','Campus eligibility, campus locations, operational NFR targets and privacy periods','Confirm with university and moderator'),
 ('A-04','Proposed assumption','Use structured enquiry and payment at handover. Defer chat and in-app payments','Confirm with buyers, sellers and mentor'),
 ('A-05','Proposed assumption','One open reservation, explicit cancellation, dual confirmation and no automatic expiry in MVP','Confirm handling for abandoned reservations'),
 ('A-06','Proposed assumption','Proposed spending and reserve. No salary cost assigned','Confirm funding eligibility'),
 ('A-07','Proposed assumption','Risk scores, stage triggers and review ownership','Calibrate at baseline review'),
 ('S-01','Simulated','Workshop responses are role-based hypotheses','01 §5 and actual elicitation template'),
 ('S-02','Simulated','One deliberate seeded defect and one illustrated escape','05 §5 and evidence/defects.csv'),
 ('E-01','Executed locally','Reference rule suite and deliberate pre-fix rerun','evidence/test_runs.json'),
 ('E-02','Executed locally','Calculation, traceability and packaging verification','evidence/validation.json and format_checks.json'),
]
# ID, label, actor, trigger, prerequisites, shall statement, alternate, postcondition, priority, UC, acceptance, cases, design
FR = [
 ('FR-01','Verify campus account','Buyer, seller','Sign-in','Campus account and provider assertion',
  'The system shall verify a campus account before allowing marketplace member actions.',
  'Reject failed, missing or expired assertions without granting a session.','Verified session or denied request.','Must','UC-01','Valid assertion grants member privileges. Invalid assertion grants none.','SC-01 WEB-01','Account.verify'),
 ('FR-02','Create and submit listing','Seller','Submit book listing','Verified owner of draft',
  'The system shall validate the listing fields, price and condition and submit valid drafts for review.',
  'Return field errors and preserve Draft when validation fails.','Valid draft becomes PendingReview.','Must','UC-02','Every required field and rule passes before the queue entry is created.','P01 P02 P03 P04 P05 P06 P07 P08 P09 P10 P11 P12 P13 P14 P15 C01 C02 C03 C04 C05 C06 C07 C08 C09 C10 TX-01 TX-02 TX-03 TX-04 SC-02 WEB-02','Listing.submit'),
 ('FR-03','Search available books','Buyer','Run search','Verified campus session',
  'The system shall search Active listings by title or ISBN and apply price and condition filters.',
  'Return an empty result when no Active listing qualifies. Reject malformed filters.','Paginated matching results retain filter values.','Must','UC-03','Only matching Active records are returned with stable order by listing ID.','WEB-03','Catalogue.search'),
 ('FR-04','Moderate listings','Moderator','Open or decide pending case','Authorized moderator, listing PendingReview',
  'The system shall queue submissions, publish approved permitted listings and retain reasons for rejection.',
  'Prohibited listings cannot be approved. Missing rejection reason or invalid review leaves the status unchanged.','Active or Rejected plus audit event on successful decision.','Must','UC-04','Apply moderation decision rules MD-1 through MD-7.','M01 M02 M03 M04 M05 M06 M07 M08 M09 M10 SC-15 WEB-04','ModerationCase.decide'),
 ('FR-05','Edit, resubmit or withdraw','Seller','Edit or withdraw own listing','Verified owner and allowed lifecycle state',
  'The system shall permit owner edits in Draft, Rejected and Active, and withdrawals in eligible states.',
  'Block other users, PendingReview edits, and edits or withdrawals while Reserved or terminal.','Edit sets Draft and hides prior publication. Withdrawal becomes terminal.','Must','UC-05','A rejected listing can be resubmitted with its original ID. Active edits return to review via Draft.','SC-03 SC-04 SC-05 SC-12 SC-16 WEB-05','Listing.edit / withdraw'),
 ('FR-06','Reserve a book','Buyer','Reserve an Active book','Verified non-owner buyer',
  'The system shall establish one live reservation for an Active listing.',
  'Deny ineligible, own-listing, duplicate or concurrent second reservation.','One reservation is recorded and listing becomes Reserved atomically.','Must','UC-06','Two parallel attempts yield one successful reservation and one conflict in the product.','SC-06 SC-07 SC-08 WEB-06','Reservation.reserve'),
 ('FR-07','Send structured enquiry','Buyer, seller','Ask about a book or reply','Verified buyer and owner seller. Listing Active at enquiry creation',
  'The system shall relay a fixed-topic enquiry and fixed-choice seller response through private participant views.',
  'Reject unauthorized recipients and stale listing requests.','Enquiry and optional response visible only to its participants and authorized review.','Should','UC-07','Buyer submits a fixed condition or availability topic. Seller responds with fixed choices. Outsiders see neither.','WEB-07','Enquiry.send / respond'),
 ('FR-08','Coordinate campus handover','Buyer, seller','Propose or accept meeting','Participants on live reservation',
  'The system shall let the participants agree to a campus location and meeting time and cancel a live reservation.',
  'Reject outsider changes and invalid locations or past times.','Accepted plan is private. A valid cancellation reactivates the listing and clears confirmations.','Must','UC-08','Participants can cancel prior to completion and a fresh reservation can follow.','SC-09 SC-10 WEB-08','Reservation.plan / cancel'),
 ('FR-09','Record completion','Buyer, seller','Confirm after handover','Live reservation and accepted past or current campus plan',
  'The system shall record one completed exchange after both participants confirm the handover.',
  'Reject outsiders, premature confirmations and duplicate confirmation effects.','Sold with one exchange ID for the reservation.','Must','UC-09','Two distinct confirmations create one exchange record. Replays add none.','SC-11 SC-13 SC-14 WEB-09','Reservation.confirm / Sale.record'),
 ('FR-10','Measure adoption','Mentor, moderator','Request reporting period','Authorized reporting role and defined semester window',
  'The system shall export aggregate counts of distinct first-published listing IDs and completed exchange IDs for the semester.',
  'Reject unauthorized requests or invalid time intervals.','Timestamped aggregate contains no personal identifiers.','Should','UC-10','Repeated publication and repeated completion events do not inflate the counts.','WEB-10','Reporting.adoption'),
 ('FR-11','Exchange real-time chat messages','Buyer, seller','Open chat','Eligible participants with an allowed listing context',
  'The future release shall relay ordered chat messages to the conversation participants.',
  'Deny outsiders and deduplicate retries.','One message per idempotency key.','Won’t this release','UC-11','Verify participant-only delivery, order and retry behavior if approved for delivery.','DEF-11','Future conversation service'),
 ('FR-12','Process in-app payment','Buyer','Choose future in-app checkout','Active participant reservation and enabled payment provider',
  'The future release shall track provider-confirmed payment status through a payment adapter.',
  'Keep failed or pending attempts distinct from completed payment and ignore duplicate events.','Payment status is recorded separately from shipment-free handover completion.','Won’t this release','UC-12','Successful, failed and repeated provider events produce one valid payment record with correct status.','DEF-12','Future PaymentPort')
]
# ID, domain, target, protocol, threshold, priority, test, design
NFR = [
 ('NFR-01','Trust and safety','Every published listing has an approval audit record. Every rejection has a reason.',
  'Seed 30 submitted listings in staging including 10 prohibited and 10 discretionary rejections. Attempt bypass and export matching status/audit records. Include admin API.','30/30 match policy. Zero bypasses and zero missing required records.','Must','NV-01','ModerationCase / AuditEvent'),
 ('NFR-02','Security and privacy','No unauthorized participant or moderator endpoint disclosure. Aggregate reports contain no account IDs.',
  'Exercise 24 anonymous, outsider, wrong-role and revoked-session API attempts plus five aggregate exports. Inspect status and payload.','24/24 attempts denied without restricted payload. 5/5 exports contain only aggregates.','Must','NV-02','Account / access policy / Reporting'),
 ('NFR-03','Usability','A first-time seller can submit a permitted textbook in three minutes.',
  'Observe 10 consenting campus users using a phone browser with a verified session and prepared book data. Time from listing form open to confirmation. No coaching.','At least 8/10 complete within 180 seconds.','Should','NV-03','Listing form'),
 ('NFR-04','Accessibility','Core seller and buyer journeys work with keyboard only and normal text contrast is at least 4.5:1.',
  'Run four journeys (sign-in, submit, search, reserve) on one current desktop browser and measure foreground/background contrast on all journey screens.','4/4 journeys complete without traps and 100% of normal text samples meet 4.5:1.','Must','NV-04','Web interface'),
 ('NFR-05','Availability','At least 99.0% successful synthetic readiness checks during a 30-day pilot.',
  'Probe sign-in readiness and catalogue every 5 minutes from two locations. A sample succeeds when both probes pass within 5 seconds. Exclude only independently confirmed probe outages. Count maintenance.','At least 99.0% of valid paired samples pass and at least 95% of scheduled pairs are valid.','Should','NV-05','Runtime / monitoring'),
 ('NFR-06','Performance and capacity','Search response p95 ≤ 1 second under the stated staging load.',
  'Seed 1,000 Active listings and 500 non-Active listings. Run 20 concurrent clients at one mixed-filter search per second each for 10 minutes after a 2-minute warm-up. Include network roundtrip from same region.','p95 ≤ 1,000 ms and HTTP error rate under 1%.','Should','NV-06','Catalogue / indexed storage'),
 ('NFR-07','Recovery','Recover within 4 hours with at most 24 hours of data loss.',
  'Restore latest daily backup into isolated staging twice from interruption start. Compare restore timestamp and sample 20 record relationships per run.','2/2 within RTO and RPO. 40/40 associations intact.','Must','NV-07','Managed store and backup'),
 ('NFR-08','Maintainability','Every central business rule has an automated regression in the product build.',
  'Compare product CI rule coverage with the 10 BR IDs after every candidate build. Verify a deliberately failing rule check blocks promotion.','10/10 have a passing automated case and one injected regression blocks promotion.','Should','NV-08','Domain services / CI'),
]
RULES = [
 ('BR-01','Price','Use text with ASCII digits, optional leading minus, and optional decimal point followed by one or two digits. Leading zeros are allowed. Reject empty, whitespace, signs other than minus, separators, exponent notation and excess precision. Convert to integer paise. Accept ₹1.00 through ₹5,000.00 inclusive.'),
 ('BR-02','Condition','Require an integer 1–5. 1 = heavily worn but usable, 2 = worn, 3 = fair, 4 = good, 5 = like new. Reject strings, booleans and fractional values at the domain boundary.'),
 ('BR-03','Listing data','Require title (1–120), author (1–100), edition (1–40) after trimming, price and condition. Optional ISBN is exactly 10 or 13 digits when present. No checksum validation in baseline.'),
 ('BR-04','Moderation','Only an authorized moderator may decide PendingReview. Approve permitted physical textbooks. Reject disclosed prohibited items (counterfeit copies, pirated editions, and non-textbook items) with reason. A prohibited item takes precedence over requested approval. Record previous state, new state, reviewer and reason for rejection.'),
 ('BR-05','Eligibility and ownership','Require verified student sessions for seller and buyer actions. Only the owner may edit, submit, or withdraw a listing. Moderation and reporting are role-restricted.'),
 ('BR-06','Reservation uniqueness','Only a verified non-owner may reserve an Active listing. Enforce one live reservation per listing atomically. Historical canceled reservations can coexist. MVP uses explicit cancellation with no automatic expiry.'),
 ('BR-07','Cancellation and withdrawal','Either participant can cancel before completion, including after the first confirmation. Return to Active and clear confirmations. Owner can withdraw Draft, PendingReview, Rejected or Active. Reserved listings must be canceled before withdrawal.'),
 ('BR-08','Completion','Require an accepted campus plan whose meeting time has arrived and confirmation from both original participants. Reject outsiders and prevent repeat effects. One exchange per reservation. Completion records handover only.'),
 ('BR-09','Enquiry privacy','Allow fixed topics and fixed responses. Show them only to participants and an authorized moderator when reviewing abuse. Do not publish personal contact data.'),
 ('BR-10','Counting','Count a listing by first Active event timestamp and listing ID, and an exchange by completion timestamp and exchange ID, within a half-open first-semester reporting window. Exclude demo/test records and administrative invalidations.'),
]
# ID, category, owner, P, I, cause-event-effect, trigger, response, contingency, residual, cadence
RISKS = [
 ('RK-01','Schedule','A',4,5,'Coursework compresses staffed weekdays and pushes integration toward exams.','Any student projects under 12 h next week, or finish exceeds Week 8.','Reforecast actual capacity weekly and keep exam weeks blocked.','Freeze Must scope, move documentation in parallel if feasible, resume after Week 10 if needed.','Medium','Weekly and each milestone'),
 ('RK-02','Scope','A',4,4,'Pressure to add chat or checkout increases integration effort and threatens baseline dates.','Any deferred feature is requested for the MVP or approved changes add over 12 h.','Require impact assessment and retain the baseline Must backlog.','Defer change or rebaseline with explicit substitution and mentor review.','Medium','Weekly and on change'),
 ('RK-03','Identity','D',3,5,'A weak verification path lets outsiders act as students and misuse handovers.','One successful staging bypass or more than five failed assertions per account in 15 min.','Verify trusted campus assertions and deny privileges on failure.','Suspend affected access, expire sessions and review audit evidence before resuming.','Medium','Each build and daily in pilot'),
 ('RK-04','Catalogue abuse','C',3,4,'Counterfeit, pirated or unrelated books reach buyers after weak moderation.','One prohibited listing is published.','Pre-publication queue with reasons and reviewer guidance.','Withdraw offending public records and review related queue entries.','Medium','Daily in pilot'),
 ('RK-05','Operations','C',4,3,'Participants miss handovers and tie up inventory.','Over 20% cancellations/no-shows in a cohort of at least 20 reservations.','Use agreed meeting plans and visible cancellation.','Ask participants to release stalled reservations and review policy.','Medium','Weekly in pilot'),
 ('RK-06','Privacy','D',2,5,'Private enquiry or account information is exposed in search or reporting.','One private field appears in a public or aggregate payload.','Use allowlisted output fields and fixed enquiry choices.','Restrict affected endpoints, revoke exposed access if relevant, investigate logs.','Medium','Each build and daily in pilot'),
 ('RK-07','Moderation capacity','C',3,3,'Queue volume grows faster than student reviewers can process it.','Over 20 pending records or oldest pending item exceeds 48 hours.','Batch policy checks and rotate review duty.','Use a standby reviewer and pause new listing intake if needed.','Low','Daily in pilot'),
 ('RK-08','Integration','D',3,4,'Interface changes introduce state mismatches across listing and exchange modules.','One broken contract case or duplicate exchange in staging.','Freeze request/response contracts at M2 and run regressions before M3.','Revert candidate and isolate affected path pending retest.','Medium','Each merge and milestone'),
 ('RK-09','Data loss','B',2,5,'Store failure or a bad migration deletes listings or exchanges.','Backup older than 24 hours or restore exceeds 4 hours.','Daily backup and isolated restore drill.','Pause writes, restore verified backup and reconcile exchange records.','Medium','Daily backup and every candidate'),
 ('RK-10','Adoption','A',3,4,'Low awareness yields too few campus books and exchanges.','By pilot Week 4 fewer than 100 listings or 30 exchanges are recorded.','Use campus outreach and monitor separate adoption counts.','Run targeted onboarding with participating campus groups.','Medium','Weekly in pilot'),
 ('RK-11','Policy dependency','D',2,4,'Campus account or handover policy approval is delayed and blocks pilot readiness.','Integration access unavailable at M2 or safe venues unconfirmed at M3.','Request eligibility and venue constraints during elicitation.','Keep pilot closed while testing with a staging identity stub and sample venue data.','Low','Each milestone'),
]
