# Estimation and Schedule Notes

ThriftKart, Case Study 72  
Arnesh Munj, Roll No. 150096725034  
Semester III End-Semester Project

## 1. Supplied baseline

The O, M and P values are taken as person-days of effort. Each person-day is six productive hours. The supplied hours use TE = (O + 4M + P) / 6, multiplied by six.

| Package | Weighted arithmetic | Person-days | Person-hours |
|---|---|---:|---:|
| Listing and search | (4 + 4 × 6 + 12) / 6 | 6.6666667 | 40 |
| Chat between buyer and seller | (3 + 4 × 5 + 10) / 6 | 5.5 | 33 |
| Payments | (3 + 4 × 4 + 9) / 6 | 4.6666667 | 28 |
| Admin moderation | (2 + 4 × 3 + 6) / 6 | 3.3333333 | 20 |
| Testing | (3 + 4 × 4 + 7) / 6 | 4.3333333 | 26 |
| Total | 147 / 6 | 24.5 | 147 |

Normal capacity is 4 × 3 × 5 = 60 person-hours per week or 10 person-days per week. 147/60 = 2.45 pooled productive weeks. This quotient assumes all effort is perfectly divisible across the team. Dependency ordering, daily caps and specialist ownership determine feasible elapsed time.

The workbook includes per-package SD = (P − O)/6 and variance = SD². For listing/search this gives 8/6 = 1.3333333 person-days and 64/36 = 1.7777778 person-days squared. These are three-point heuristics, with no project-duration confidence interval inferred. Dependencies, common disruptions and changing critical paths undermine an unconditional aggregation of variances.

## 2. Scope and overhead

The MVP retains listing/search (40 h), moderation (20 h) and testing (26 h), totaling 86 h. The supplied chat and payment rows remain at 33 h and 28 h in the baseline and are outside the MVP. T07 adds a separately assumed 12 h for structured enquiry. T06 adds 12 h for eligibility. T08 adds 15 h for reservation, handover, reporting and integration. The MVP with these additions uses 125 h, or 20.8333 person-days.

T01, T02, T03, T10 and T11 add 10 + 12 + 9 + 12 + 6 = 49 h for requirements and planning, UML, test design and risk, documentation, and closure. The full WBS is 174 h or 29 person-days. T03 owns test design and T09 owns test execution. T07 provides the replacement contact option. T08 is a separate exchange and cross-module integration task. Manual payment does not create a coding task or a precise saving estimate. Hours spent creating the academic artifacts are outside the product WBS.

## 3. Reading the workbook

Inputs and Capacity preserve supplied facts. PERT and Summary compute the scope comparison. WBS shows planned work and allocations. CPM gives the full passes and uses the WBS predecessor structure. Leveled start indexes are staffing decisions. Resources and Daily allocation compute staffed hours from the proposed staffing and leveled starts. Gantt shows the pre-exam finish and Weeks 9–10 blackout. Budget, Risks, Assumptions and Traceability hold the associated registers. The Assumptions and Traceability tabs satisfy workbook group 07.

Dependency-only finish is the boundary at index 28. Resource leveling shifts it to index 31, Week 7, Day 1 close. See Project Plan §§3–4 for the two paths, float and calendar conversion. Do not infer a new leveled schedule from PERT input edits alone. Update staff and schedule inputs in the baseline and regenerate the exports to reconcile them.

The numbers are a planning baseline. Identity integration, policy decisions, part-time coordination, assessment interruptions, defects and scope changes can alter the critical sequence. Use weekly capacity checks and milestone reviews to update the forecast.
