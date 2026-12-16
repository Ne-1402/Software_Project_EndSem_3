# Case Study 72 and Compliance Matrix

Arnesh Munj, Roll No. 150096725034  
Semester III End-Semester Project  
Software Engineering & Project Management  
B.Tech CSE 2025–29, ITM Skills University

## 1. Case statement

Students at a university spend an average of ₹6,500 each year on textbooks, most used for one semester. A student startup proposes a web marketplace where seniors list used books, juniors buy them, and handover occurs on campus. Four second-year founders have a ₹1.5 lakh incubation grant and exams in nine weeks. Their mentor requires a project plan before coding after a previous hackathon project was abandoned half-built.

| Work package | Optimistic (days) | Most likely (days) | Pessimistic (days) |
|---|---:|---:|---:|
| Listing and search | 4 | 6 | 12 |
| Chat between buyer and seller | 3 | 5 | 10 |
| Payments | 3 | 4 | 9 |
| Admin moderation | 2 | 3 | 6 |
| Testing | 3 | 4 | 7 |

Availability is four students × three productive hours per weekday, five weekdays per week, and six productive hours per person-day. Exam Weeks 9–10 have zero project work. The first-semester targets are 500 books listed and 150 transactions. The supplied work package values are effort inputs for three-point estimation. The student roles and week/day indexes are relative.

## 2. Objective and evidence coverage

| Objective or requested check | Exact artifact and location | Evidence status |
|---|---|---|
| Analyze the case and elicit four stakeholder roles | `01_SRS.pdf` §5.1–5.3. Agenda, questions, template and simulated record | Document analysis completed. Case workshop simulated. Real workshop open. |
| Complete the IEEE 830-style SRS including interfaces, data and roles | `01_SRS.docx` and `01_SRS.pdf` §§1–5. `sources/01_SRS.md` editable | Packaged |
| Exactly 12 top-level FRs with complete acceptance detail and actors | `01_SRS.pdf` §3.4, FR-01–FR-12 | 12 IDs checked |
| Exactly 8 measurable NFRs and verification conditions | `01_SRS.pdf` §3.5 and `05_Test_Plan_and_Evidence.pdf` §4.1 | 8 IDs checked. Product execution planned. |
| MoSCoW, deferred tests, authorization, business rules and traceability | `01_SRS.pdf` §§3.2–3.5, 4.1–4.2. Workbook Traceability. `sources/Traceability.csv` | Priority and case/test links checked |
| Use case and class views | `02_UML_Package.pdf` §1, U01–U02. SVG/PNG in `diagrams/` | Rendered design |
| Listing and completion sequence views | `02_UML_Package.pdf` §2, U03–U04. SVG/PNG in `diagrams/` | Rendered design |
| Two activities and a guarded listing state machine | `02_UML_Package.pdf` §§2–3, U05–U07. Transition register in §3. `scripts/diagrams.py` | Rendered design and registered transitions |
| Cohesion, loose payment coupling and diagram consistency | `02_UML_Package.pdf` §§4–5, cross-diagram table. `01_SRS.pdf` §§2–4 | Design review |
| Charter, scope and feasible MVP with chat/payment disposition | `03_Project_Plan.pdf` §§1–2. `04_Estimation_Notes.md` §2 | Proposed baseline. Structured enquiry and campus payment at handover. |
| First-semester measurement and deduplication | `01_SRS.pdf` FR-10, BR-10 and §4. `05_Test_Plan_and_Evidence.pdf` WEB-10 | Measurement designed. Adoption results open. |
| WBS, owners, effort, duration, dependencies and completion criteria | `03_Project_Plan.docx` and `03_Project_Plan.pdf` §2. `sources/WBS.csv` | Packaged and reconciled |
| Dependency network, full passes, critical paths and task float | `03_Project_Plan.pdf` §3 and P01. Workbook CPM. `sources/CPM.csv` | Recurrences and network verified by script |
| Leveled Gantt, exactly four milestones and exam blackout | `03_Project_Plan.pdf` §4 and P02. Workbook Gantt, CPM and Schedule inputs | Four zero-duration boundaries, 31 staffed working days |
| Daily and weekly resource capacity and elapsed calendar mapping | `03_Project_Plan.pdf` §§3–4. Workbook Resources and Daily allocation. `sources/Daily_resources.csv` | Daily and weekly caps checked. Exam hours zero. |
| Budget ceiling, reserve, unallocated and sustainability | `03_Project_Plan.pdf` §5. Workbook Budget | Proposed allocation, no expenditure |
| Five unchanged estimates, PERT, uncertainty and productive conversion | `04_Estimation_and_Schedule.xlsx` Inputs, PERT, Capacity and Summary. `04_Estimation_Notes.md` §1 | 24.5 person-days, 147 hours, 2.45 pooled weeks |
| MVP and WBS scope distinction, overhead and fit | `04_Estimation_Notes.md` §§2–3. Workbook Summary and WBS | 125 MVP hours, 49 overhead hours, 174 WBS hours |
| Assumptions/decisions with evidence provenance | Workbook Assumptions and Traceability. `sources/Assumptions.csv` | Case, derivation, proposals, simulation and execution identified |
| Strategy, environment, roles, entry/exit and evidence links | `05_Test_Plan_and_Evidence.docx` and `05_Test_Plan_and_Evidence.pdf` §§1, 4, 5.1 | Local execution and future gates distinguished |
| Price and condition BVA, malformed and missing inputs | `05_Test_Plan_and_Evidence.pdf` §3, P01–P15 and C01–C10. `evidence/test_runs.json` | Reference cases executed |
| Equivalence classes, price and moderation decisions, feasible rule cases | `05_Test_Plan_and_Evidence.pdf` §2, PD-1–PD-6 and MD-1–MD-7 | Every feasible rule linked to passing local evidence |
| Lifecycle integration scenarios and repeat protection | `05_Test_Plan_and_Evidence.pdf` §§3–4. SC-01–SC-16 and WEB-06–WEB-09 | Reference executed. Staging, concurrency and storage checks planned. |
| Rule reference, executable harness and actual run logs | `reference_implementation/rules.py`, `scripts/run_tests.py`, `sources/test_cases.json`, `evidence/test_runs.json` | 55 clean-run cases passed |
| Defect log, seed pre-fix/post-fix, density and DRE | `05_Test_Plan_and_Evidence.pdf` §5. `evidence/defects.csv` and `evidence/metrics.json` | Seed detected and retested. DRE illustration separate. Empirical DRE unavailable. |
| At least 10 specific ranked risks and P–I matrix | `06_Risk_Register_and_Closure.docx` and `06_Risk_Register_and_Closure.pdf` §§1–2. Workbook Risks. `sources/Risk_Register.csv` | 11 proposed risks and scores |
| Top-three RMMM with owners, triggers and contingencies | `06_Risk_Register_and_Closure.pdf` §3, RK-01 to RK-03 | Planned response ownership |
| Closure-readiness, open issues, handover, lessons | `06_Risk_Register_and_Closure.pdf` §§4–5 | Academic closure checklist and separate pilot dependencies |
| A4 PDFs, editable Word/source files and chart exports | Files 01–06, `sources/`, `diagrams/`, `evidence/format_checks.json` | Typed formats, rendered exports and layout review |
| Contents, bookmarks, ZIP and reproducibility | `08_Combined_Submission.pdf`, `ThriftKart_Submission.zip`, `README.md`, `scripts/`, `evidence/validation.json` | Consolidated delivery and verification |

## 3. Open verification

Campus account integration, university policies, real stakeholder evidence, staging acceptance, privacy and accessibility procedures, recovery drills, pilot uptime, adoption results and empirical DRE require a real product or pilot. The local harness implements price, condition, listing validation, moderation and selected ownership and exchange state rules. Its fixtures stand in for verified identities and accepted handover plans. The central baseline and workbook retain all proposed assumptions for review.
