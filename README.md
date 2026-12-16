# ThriftKart academic submission

Case Study 72, Second-Hand Textbook Marketplace for College Students  
Arnesh Munj, Roll No. 150096725034  
Semester III End-Semester Project  
Software Engineering & Project Management  
B.Tech CSE 2025–29, ITM Skills University

## Submission index

1. [Case study and compliance matrix](00_Case_Study_and_Compliance_Matrix.md)
2. SRS [PDF](01_SRS.pdf), [editable Word](01_SRS.docx), [Markdown](sources/01_SRS.md)
3. UML design [PDF](02_UML_Package.pdf), [diagram exports and editable SVGs](diagrams/), [Markdown](sources/02_UML_Package.md)
4. Project plan [PDF](03_Project_Plan.pdf), [editable Word](03_Project_Plan.docx), [Markdown](sources/03_Project_Plan.md), [WBS](sources/WBS.csv), [CPM](sources/CPM.csv), [staff allocations](sources/Resources.csv) and [daily allocations](sources/Daily_resources.csv)
5. [Estimation and schedule workbook](04_Estimation_and_Schedule.xlsx), [estimation notes](04_Estimation_Notes.md) and [PERT CSV](sources/PERT.csv)
6. Test plan and evidence [PDF](05_Test_Plan_and_Evidence.pdf), [editable Word](05_Test_Plan_and_Evidence.docx), [Markdown](sources/05_Test_Plan_and_Evidence.md), [machine-readable cases](sources/test_cases.json), [run results](evidence/test_runs.json), [defects](evidence/defects.csv) and [metrics](evidence/metrics.json)
7. Risks and closure [PDF](06_Risk_Register_and_Closure.pdf), [editable Word](06_Risk_Register_and_Closure.docx), [Markdown](sources/06_Risk_Register_and_Closure.md) and [risk CSV](sources/Risk_Register.csv)
8. Assumptions, decisions and traceability for required deliverable 07 are included in the single workbook under **Assumptions** and **Traceability**. Both have CSV exports in [sources](sources/).
9. [Combined submission PDF with linked contents and bookmarks](08_Combined_Submission.pdf)

The proposed MVP uses campus verification, moderated listings, search, reservations, structured enquiries, campus handover and dual confirmation. Payment takes place at handover. Real-time chat and integrated checkout are deferred. The reference implementation covers a subset of rule behavior and is described below.

## Reproduce and verify

Run from inside `ThriftKart_Submission`. Calculation and rule checks need Python 3.10 or later and its standard library.

```sh
python3 -B scripts/model.py > evidence/calculations.json
python3 -B scripts/run_tests.py > evidence/test_console.txt
```

For regeneration, use `rsvg-convert` for SVG-to-PNG figures, LibreOffice headless for Word-to-PDF, Python with `python-docx`, `Pillow`, `pypdf`, `pdfplumber`, `reportlab` and `openpyxl` for rendering and verification, and Node with `@oai/artifact-tool` for workbook generation. The bundled workspace runtime used here provides Python, Node, LibreOffice and the listed libraries. On this macOS setup the PDF cover uses Arial from the system font directory, with `--font-dir` available for an equivalent local font path.

```sh
THRIFTKART_RUNTIME="$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies"
THRIFTKART_PYTHON="$THRIFTKART_RUNTIME/python/bin/python3"
THRIFTKART_SOFFICE="$THRIFTKART_RUNTIME/bin/override/soffice"

python3 -B scripts/diagrams.py
"$THRIFTKART_PYTHON" -B scripts/documents.py --soffice "$THRIFTKART_SOFFICE"
THRIFTKART_NODE_MODULES="$THRIFTKART_RUNTIME/node/node_modules" \
  THRIFTKART_PREVIEW_DIR=/tmp/thriftkart-workbook \
  "$THRIFTKART_RUNTIME/node/bin/node" scripts/workbook.mjs > evidence/workbook_console.txt
python3 -B scripts/configure_workbook.py
"$THRIFTKART_PYTHON" -B scripts/combined.py --soffice "$THRIFTKART_SOFFICE"
"$THRIFTKART_PYTHON" -B scripts/validate_submission.py --package
```

The last command verifies and writes `ThriftKart_Submission.zip` beside the submission folder. Unpack the ZIP to retain relative links. `sources/baseline.py` and `sources/test_data.py` supply the authoritative structured inputs. Change those and the document templates to regenerate all exports together. The workbook supports live analysis of supplied inputs and proposed allocations. Published PDFs, CSVs and workbook schedule labels describe the saved baseline.

## Evidence status

The clean local run passes 55 cases. The mutation run deliberately excludes the upper price bound, fails the specific case P06 and passes it on clean retest. It uses synthetic accounts, a single in-memory listing and an accepted-plan fixture. It verifies sequential duplicate protection, while product concurrency, database persistence, identity verification, web interfaces and operational acceptance remain planned.

The stakeholder workshop record is simulated. The risk register and budget use proposed values. The local rule tests support eligibility, pricing and exchange decisions within the stated harness scope. First-semester adoption targets and proposed NFR thresholds require product and pilot evidence. DRE of 50% is illustrative, and empirical production DRE is unavailable.

See the [logic checks](evidence/validation.json), [format checks](evidence/format_checks.json) and [visual review](evidence/visual_review.md).
