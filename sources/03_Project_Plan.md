# Project Plan

Arnesh Munj, Roll No. 150096725034
Semester III End-Semester Project
Software Engineering & Project Management
B.Tech CSE 2025–29, ITM Skills University


## 1. Charter and scope

ThriftKart addresses recurring textbook expenditure with a campus resale workflow. The founders have a ₹150,000 incubation grant and exams in nine weeks. The abandoned hackathon project motivates a requirements and design baseline before implementation. The academic outputs are SRS, UML, project plan, workbook, tests and risk/closure evidence. The delivery schedule models a proposed product candidate, while this submission implements a local reference for rule verification.

A feasible campus MVP covers eligibility, listing and search, pre-publication moderation, reservation, private structured enquiry, handover planning and completion reporting. Structured enquiry avoids message delivery, abuse handling and real-time infrastructure. Payment at handover avoids payment-provider integration, refund support and collection of payment credentials. It leaves disputes about money outside the system. Retain every supplied estimate in the full-feature comparison.

Targets are 500 first-published listings and 150 distinct completed exchanges in semester one. Use FR-10’s counting policy, independent of release acceptance. A designated project lead reviews changes against the Must scope, capacity and blackout. Any decision that changes the baseline records its effort and schedule impact in the assumptions and decisions register before work proceeds.

## 2. WBS and allocation

Student A owns requirements, plan and documentation. Student B owns architecture and shares listing and testing work. Student C owns moderation, enquiry and closure packaging. Student D owns eligibility and exchange integration and shares testing. These labels refer to proposed project roles. The proposed allocation assumes paired tasks can divide work into complementary parts, such as listing validation vs. search or regression execution vs. defect triage. It allocates neither perfect four-way speedup nor student salaries.

| ID | Work package | Predecessors | Duration (working days) | Effort (h) | Owner allocation (h/day) | Exit criteria |
| --- | --- | --- | --- | --- | --- | --- |
| T01 | Requirements and baseline plan | — | 4 | 10.0 | Student A 2.5 | Case analysis, workshop design, SRS and plan baseline |
| M1 | Requirements baseline | T01 | 0 | 0 | Checkpoint | Baseline recorded at end of preceding work block |
| T02 | Architecture and UML | M1 | 4 | 12 | Student B 3 | Diagrams and interfaces reviewed for lifecycle consistency |
| T03 | Test design and risk planning | M1 | 3 | 9 | Student A 3 | Decision coverage and risk responses reviewed |
| M2 | Design baseline | T02 T03 | 0 | 0 | Checkpoint | Design and QA baselines ready |
| T04 | Listing and search | M2 | 8 | 40.0 | Student A 2.5, Student B 2.5 | Listing validation, visibility and search demonstration |
| T05 | Admin moderation | M2 | 7 | 20.0 | Student C 2.857 | Queue, decision reasons and audit checks |
| T06 | Campus eligibility | M2 | 4 | 12 | Student D 3 | Eligibility and role contract verified |
| T07 | Structured enquiry | T06 | 4 | 12 | Student C 3 | Private request and fixed response verified |
| T08 | Reservation, completion and integration | T04 T05 T07 | 5 | 15 | Student D 3 | Exchange flow, aggregate export and interfaces integrated |
| M3 | Integrated candidate | T08 | 0 | 0 | Checkpoint | Integrated candidate ready for QA |
| T09 | Testing | M3 | 5 | 26.0 | Student B 2.6, Student D 2.6 | Candidate test report and regression disposition |
| T10 | Operational documentation | M3 | 4 | 12 | Student A 3 | Runbook, ownership and handover materials |
| T11 | Closure and contingency review | T09 T10 | 2 | 6 | Student C 3 | Evidence inventory, open risks and closure note |
| M4 | Closure readiness | T11 | 0 | 0 | Checkpoint | Handover package ready for acceptance review |

T01 covers elicitation design and baselining before coding. T03 designs tests and prepares the risk baseline. T09 executes tests and handles regression after integration. T10 documents operations, and T11 reviews closure and evidence. T08 owns exchange flow, tiny reporting output and cross-module contract wiring. T07 is the structured enquiry replacement. The manual payment choice adds no standalone payment implementation task. T08 is new exchange and integration effort and is independent of the provided Payments row.

## 3. Effort, calendar and dependencies

A person-day is six productive person-hours. One student weekday has up to three productive hours. A fully available team week provides 4 × 3 × 5 = 60 person-hours. CPM uses elapsed working weekdays. Index zero is Week 1, Day 1 start. For nonmilestones, EF is the exclusive finish boundary. Milestones consume zero duration and record the preceding staffed day’s close. All review effort is included in work packages before the checkpoints.

The forward pass uses ES = max predecessor EF (or zero) and EF = ES + duration. For the backward pass, the finish milestone has LF equal to the network finish. Other tasks have LF = min successor LS, then LS = LF − duration. Total float = LS − ES = LF − EF. For T05, ES = 8, EF = 15, LF = 16 and LS = 9, yielding one working day of float. For T08, the longest predecessor chain gives ES = max(16, 15, 16) = 16.

![Figure P01. Activity-on-node dependency network](../diagrams/P01_Dependency_Network.svg)


| ID | Pred | Dur | ES | EF | LS | LF | Float | Leveled ES–EF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | — | 4 | 0 | 4 | 0 | 4 | 0 | 0–4 |
| M1 | T01 | 0 | 4 | 4 | 4 | 4 | 0 | 4–4 |
| T02 | M1 | 4 | 4 | 8 | 4 | 8 | 0 | 4–8 |
| T03 | M1 | 3 | 4 | 7 | 5 | 8 | 1 | 4–7 |
| M2 | T02 T03 | 0 | 8 | 8 | 8 | 8 | 0 | 8–8 |
| T04 | M2 | 8 | 8 | 16 | 8 | 16 | 0 | 8–16 |
| T05 | M2 | 7 | 8 | 15 | 9 | 16 | 1 | 8–15 |
| T06 | M2 | 4 | 8 | 12 | 8 | 12 | 0 | 8–12 |
| T07 | T06 | 4 | 12 | 16 | 12 | 16 | 0 | 15–19 |
| T08 | T04 T05 T07 | 5 | 16 | 21 | 16 | 21 | 0 | 19–24 |
| M3 | T08 | 0 | 21 | 21 | 21 | 21 | 0 | 24–24 |
| T09 | M3 | 5 | 21 | 26 | 21 | 26 | 0 | 24–29 |
| T10 | M3 | 4 | 21 | 25 | 22 | 26 | 1 | 24–28 |
| T11 | T09 T10 | 2 | 26 | 28 | 26 | 28 | 0 | 29–31 |
| M4 | T11 | 0 | 28 | 28 | 28 | 28 | 0 | 31–31 |

### Dependency-critical paths

T01 → M1 → T02 → M2 → T04 → T08 → M3 → T09 → T11 → M4

T01 → M1 → T02 → M2 → T06 → T07 → T08 → M3 → T09 → T11 → M4

Zero-float tasks lie on at least one of these paths. Non-critical tasks are T03 (1 day), T05 (1 day) and T10 (1 day). The logical finish is the exclusive boundary at index 28, Week 6, Day 3 close.


## 4. Resource-feasible schedule

Student C works on T05 at 20/7 hours per weekday. Dependency-only T07 could start at index 12 but would overlap T05, which finishes at index 15. Giving T05 its early slot and then staffing T07 sequentially shifts T07 three days and moves downstream integration and closure. The Gantt uses the feasible 31-day result. This is a proposed feasible allocation, with no claim of global scheduling optimality. Logical criticality remains the dependency-only CPM definition.

![Figure P02. Resource-feasible Gantt and exam blackout](../diagrams/P02_Gantt.svg)


| Week | Student A (h) | Student B (h) | Student C (h) | Student D (h) | Used (h) | Capacity (h) | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 13.00 | 3.00 | 0.00 | 0.00 | 16.00 | 60 | Normal |
| 2 | 11.00 | 14.00 | 5.71 | 6.00 | 36.71 | 60 | Normal |
| 3 | 12.50 | 12.50 | 14.29 | 6.00 | 45.29 | 60 | Normal |
| 4 | 2.50 | 2.50 | 12.00 | 3.00 | 20.00 | 60 | Normal |
| 5 | 3.00 | 2.60 | 0.00 | 14.60 | 20.20 | 60 | Normal |
| 6 | 9.00 | 10.40 | 3.00 | 10.40 | 32.80 | 60 | Normal |
| 7 | 0.00 | 0.00 | 3.00 | 0.00 | 3.00 | 60 | Normal |
| 8 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 60 | Normal |
| 9 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | Exam blackout |
| 10 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | Exam blackout |
| 11 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 60 | Normal |

| ID | Checkpoint | Boundary | Calendar | Evidence criterion |
| --- | --- | --- | --- | --- |
| M1 | Requirements baseline | 4 | W1 D4 close | Baseline recorded at end of preceding work block |
| M2 | Design baseline | 8 | W2 D3 close | Design and QA baselines ready |
| M3 | Integrated candidate | 24 | W5 D4 close | Integrated candidate ready for QA |
| M4 | Closure readiness | 31 | W7 D1 close | Handover package ready for acceptance review |

Work indexes 0–39 map to calendar weekdays 0–39. The next work index, 40, maps to calendar weekday 50 (Week 11, Day 1), skipping ten exam weekdays. A boundary at the end of index 39 is Week 8, Day 5 close. As scheduled, all four checkpoints occur before exams. Nine working weekdays remain in Weeks 7–8 after planned closure as schedule headroom. They carry zero scheduled baseline work.

## 5. Proposed budget and sustainability

| Allocation | INR | Basis |
| --- | --- | --- |
| Pilot hosting and backups | ₹12,000 | Proposed six-month allowance for managed hosting and recoverable backups |
| Campus communications | ₹4,000 | Proposed allowance for posters and onboarding materials |
| Handover pilot logistics | ₹3,000 | Proposed allowance for signs and meeting-point materials |
| Operational reserve | ₹6,000 | Release only after a documented change or incident review |
| Total incl. reserve | ₹25,000 | Proposed ceiling on allocations |
| Grant ceiling | ₹150,000 | Case statement §1 |
| Unallocated | ₹125,000 | Grant ceiling less all allocations |

Charges are proposed planning allowances. The ₹6,000 reserve is included in the ₹25,000 allocation, leaving ₹125,000 unallocated. The team can start with modest managed infrastructure, size storage with monitored demand, and review recurring costs at pilot close. Financial approval and institutional integration remain open.
