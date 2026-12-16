# Project Plan

## 1. Charter and scope

ThriftKart addresses recurring textbook expenditure with a campus resale workflow. The founders have a ₹150,000 incubation grant and exams in nine weeks. The abandoned hackathon project motivates a requirements and design baseline before implementation. The academic outputs are SRS, UML, project plan, workbook, tests and risk/closure evidence. The delivery schedule models a proposed product candidate, while this submission implements a local reference for rule verification.

A feasible campus MVP covers eligibility, listing and search, pre-publication moderation, reservation, private structured enquiry, handover planning and completion reporting. Structured enquiry avoids message delivery, abuse handling and real-time infrastructure. Payment at handover avoids payment-provider integration, refund support and collection of payment credentials. It leaves disputes about money outside the system. Retain every supplied estimate in the full-feature comparison.

Targets are 500 first-published listings and 150 distinct completed exchanges in semester one. Use FR-10’s counting policy, independent of release acceptance. A designated project lead reviews changes against the Must scope, capacity and blackout. Any decision that changes the baseline records its effort and schedule impact in the assumptions and decisions register before work proceeds.

## 2. WBS and allocation

Student A owns requirements, plan and documentation. Student B owns architecture and shares listing and testing work. Student C owns moderation, enquiry and closure packaging. Student D owns eligibility and exchange integration and shares testing. These labels refer to proposed project roles. The proposed allocation assumes paired tasks can divide work into complementary parts, such as listing validation vs. search or regression execution vs. defect triage. It allocates neither perfect four-way speedup nor student salaries.

{{wbs}}

T01 covers elicitation design and baselining before coding. T03 designs tests and prepares the risk baseline. T09 executes tests and handles regression after integration. T10 documents operations, and T11 reviews closure and evidence. T08 owns exchange flow, tiny reporting output and cross-module contract wiring. T07 is the structured enquiry replacement. The manual payment choice adds no standalone payment implementation task. T08 is new exchange and integration effort and is independent of the provided Payments row.

## 3. Effort, calendar and dependencies

A person-day is six productive person-hours. One student weekday has up to three productive hours. A fully available team week provides 4 × 3 × 5 = 60 person-hours. CPM uses elapsed working weekdays. Index zero is Week 1, Day 1 start. For nonmilestones, EF is the exclusive finish boundary. Milestones consume zero duration and record the preceding staffed day’s close. All review effort is included in work packages before the checkpoints.

The forward pass uses ES = max predecessor EF (or zero) and EF = ES + duration. For the backward pass, the finish milestone has LF equal to the network finish. Other tasks have LF = min successor LS, then LS = LF − duration. Total float = LS − ES = LF − EF. For T05, ES = 8, EF = 15, LF = 16 and LS = 9, yielding one working day of float. For T08, the longest predecessor chain gives ES = max(16, 15, 16) = 16.

{{P01_Dependency_Network}}

{{cpm}}

{{critical}}

## 4. Resource-feasible schedule

Student C works on T05 at 20/7 hours per weekday. Dependency-only T07 could start at index 12 but would overlap T05, which finishes at index 15. Giving T05 its early slot and then staffing T07 sequentially shifts T07 three days and moves downstream integration and closure. The Gantt uses the feasible 31-day result. This is a proposed feasible allocation, with no claim of global scheduling optimality. Logical criticality remains the dependency-only CPM definition.

{{P02_Gantt}}

{{resources}}

{{milestones}}

Work indexes 0–39 map to calendar weekdays 0–39. The next work index, 40, maps to calendar weekday 50 (Week 11, Day 1), skipping ten exam weekdays. A boundary at the end of index 39 is Week 8, Day 5 close. As scheduled, all four checkpoints occur before exams. Nine working weekdays remain in Weeks 7–8 after planned closure as schedule headroom. They carry zero scheduled baseline work.

## 5. Proposed budget and sustainability

{{budget}}

Charges are proposed planning allowances. The ₹6,000 reserve is included in the ₹25,000 allocation, leaving ₹125,000 unallocated. The team can start with modest managed infrastructure, size storage with monitored demand, and review recurring costs at pilot close. Financial approval and institutional integration remain open.
