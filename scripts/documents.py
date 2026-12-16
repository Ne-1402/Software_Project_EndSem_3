"""Build editable Word reports and fully expanded Markdown from one set of source tables."""
import json
import re
import tempfile
from pathlib import Path
from subprocess import run

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt, RGBColor
from PIL import Image

from model import *
from test_data import *

BASE = ROOT/'sources'/'templates'
NAVY='233B50'
TEAL='176657'
TINT='EAF2F2'
INK='253744'

def paper(title):
    doc=Document()
    section=doc.sections[0]
    section.page_width,section.page_height=Mm(210),Mm(297)
    section.top_margin,section.bottom_margin=Mm(19),Mm(18)
    section.left_margin=section.right_margin=Mm(19)
    section.header_distance,section.footer_distance=Mm(8),Mm(8)
    doc.core_properties.author=IDENTITY[0]
    doc.core_properties.title=f'ThriftKart — {title}'
    styles=doc.styles
    for name,size,color in [('Normal',10.5,INK),('Title',27,NAVY),('Heading 1',16,NAVY),('Heading 2',13,TEAL),('Heading 3',11,NAVY),('Caption',9,NAVY),('List Bullet',10.5,INK)]:
        style=styles[name]
        style.font.name='Arial'
        style.font.size=Pt(size)
        style.font.color.rgb=RGBColor.from_string(color)
        style.paragraph_format.space_after=Pt(5 if name=='Normal' else 6)
        if name.startswith('Heading'):
            style.paragraph_format.space_before=Pt(11)
            style.paragraph_format.keep_with_next=True
            style.font.bold=True
        if name=='Normal':
            style.paragraph_format.line_spacing=1.13
    for border in styles['Title'].element.xpath('./w:pPr/w:pBdr/w:bottom'):
        border.set(qn('w:val'),'nil')
    head=section.header.paragraphs[0]
    tag=head.add_run('THRIFTKART  /  CASE STUDY 72')
    tag.bold=True
    tag.font.name='Arial'
    tag.font.size=Pt(8)
    tag.font.color.rgb=RGBColor.from_string(TEAL)
    foot=section.footer.paragraphs[0]
    foot.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    run_=foot.add_run(f'{title}    /    ')
    run_.font.size=Pt(8)
    field=OxmlElement('w:fldSimple')
    field.set(qn('w:instr'),'PAGE')
    foot._p.append(field)
    return doc

def para(doc, value, style=None):
    p=doc.add_paragraph(style=style)
    for span in re.split(r'(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)',str(value)):
        if not span:
            continue
        if span.startswith('**') and span.endswith('**'):
            p.add_run(span[2:-2]).bold=True
        elif span.startswith('*') and span.endswith('*'):
            p.add_run(span[1:-1]).italic=True
        elif span.startswith('`') and span.endswith('`'):
            p.add_run(span[1:-1])
        else:
            p.add_run(span)
    return p

def title_block(doc,title):
    doc.add_paragraph(title,'Title')
    p=para(doc,f'{IDENTITY[0]}  /  Roll No. {IDENTITY[1]}')
    p.runs[0].bold=True
    para(doc,IDENTITY[2])
    para(doc,IDENTITY[3])
    para(doc,IDENTITY[4])

def xml(name, attrs=None):
    el=OxmlElement('w:'+name)
    for key,value in (attrs or {}).items():
        el.set(qn('w:'+key),str(value))
    return el

def table(doc, rows, weights=None, points=9):
    n=len(rows[0])
    weights=weights or [1]*n
    widths=[Mm(172*w/sum(weights)) for w in weights]
    tab=doc.add_table(rows=0,cols=n)
    tab.alignment=WD_TABLE_ALIGNMENT.CENTER
    tab.autofit=False
    for c,width in zip(tab.columns,widths):
        c.width=width
    properties=tab._tbl.tblPr
    borders=xml('tblBorders')
    for edge in ('top','bottom','insideH'):
        borders.append(xml(edge,{'val':'single','sz':4,'color':'D5E2E6'}))
    properties.append(borders)
    pad=xml('tblCellMar')
    for side in ('top','bottom','left','right'):
        pad.append(xml(side,{'w':75,'type':'dxa'}))
    properties.append(pad)
    for i,raw in enumerate(rows):
        row=tab.add_row()
        trPr=row._tr.get_or_add_trPr()
        trPr.append(xml('cantSplit'))
        if i==0:
            trPr.append(xml('tblHeader', {'val':'true'}))
        for j,(cell,width,value) in enumerate(zip(row.cells,widths,raw)):
            cell.width=width
            cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.TOP
            if i==0 or i%2==0:
                cell._tc.get_or_add_tcPr().append(xml('shd',{'fill': NAVY if i==0 else 'F1F6F7'}))
            p=cell.paragraphs[0]
            p.paragraph_format.space_before=p.paragraph_format.space_after=Pt(0)
            p.paragraph_format.line_spacing=1.07
            p.paragraph_format.keep_with_next=i==0
            if isinstance(value,(int,float)):
                p.alignment=WD_ALIGN_PARAGRAPH.RIGHT
            r=p.add_run(str(value))
            r.font.size=Pt(points)
            r.font.name='Arial'
            r.bold=i==0
            r.font.color.rgb=RGBColor.from_string('FFFFFF' if i==0 else INK)
    doc.add_paragraph().paragraph_format.space_after=Pt(0)

def graphic(doc,filename,label):
    path=ROOT/'diagrams'/(filename+'.png')
    with Image.open(path) as img:
        w,h=img.size
    mm=min(171,208*w/h)
    p=doc.add_paragraph()
    p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next=True
    p.add_run().add_picture(str(path),width=Mm(mm))
    p=para(doc,label,'Caption')
    p.alignment=WD_ALIGN_PARAGRAPH.CENTER

FIGURES={
 'U01_Use_Cases':'Figure U01. Student, moderator and mentor use cases',
 'U02_Class':'Figure U02. Domain class model and multiplicities',
 'U03_List_a_Book':'Figure U03. Submit and moderate a listing',
 'U04_Complete_a_Sale':'Figure U04. Reservation, handover and completion sequence',
 'U05_Listing_Activity':'Figure U05. Seller and moderator swimlanes',
 'U06_Purchase_Activity':'Figure U06. Reservation and handover activity',
 'U07_Listing_State':'Figure U07. Listing lifecycle',
 'P01_Dependency_Network':'Figure P01. Activity-on-node dependency network',
 'P02_Gantt':'Figure P02. Resource-feasible Gantt and exam blackout',
}

dictionary = [
 ('Account','id, role set, eligibility, verification timestamp','Institution adapter supplies verified status. Keep role data private.'),
 ('BookDetails','title, author, edition, ISBN','Owned value object. BR-03 limits.'),
 ('Listing','id, owner ID, BookDetails, pricePaise, condition, state, firstPublishedAt','ID immutable across edits. Paise integer.'),
 ('ModerationCase','id, listing ID, reviewer ID, action, reason, timestamp','Link decision and audit event.'),
 ('Enquiry','id, listing ID, buyer ID, seller ID, topic, fixed response, timestamp','Visibility and retention per BR-09.'),
 ('Reservation','id, listing ID, buyer ID, accepted campus plan, confirmer set, status','One live record per listing with historical cancellations retained.'),
 ('Sale','ID, reservation ID, completion timestamp','Unique per reservation. No payment verification data.'),
 ('AuditEvent','id, entity ID, actor ID, action, previous/current state, time','Append alongside successful review decisions.'),
 ('Adoption export','semester window, listing count, completed exchange count, generated time','Aggregate only.'),
]
authorization = [
 ('Verify account','Yes','Eligible assertion','Eligible assertion','Role session','Role session'),
 ('Search Active','No','Yes','Yes','As student','No'),
 ('Submit/edit/withdraw','No','No','Owned only','No','No'),
 ('Review pending','No','No','No','Moderate','No'),
 ('Enquiry / private meeting','No','Participant','Participant','Authorized abuse review','No'),
 ('Reserve','No','Active, non-owner','As non-owner buyer','No','No'),
 ('Cancel / confirm','No','Participant','Participant','No','No'),
 ('Export counts','No','No','No','Report role','Report role'),
]
design_trace = [
 ('Seller / U01','UC-02, UC-05','Listing, BookDetails','submit, edit, withdraw / U03 U05 U07','FR-02, FR-05','SC-02–05, SC-12, SC-16'),
 ('Moderator / U01','UC-04','ModerationCase, AuditEvent','decide / U03 U05 U07','FR-04, NFR-01','M01–M10, SC-15, NV-01'),
 ('Buyer / U01','UC-03, UC-06','Catalogue, Reservation','search, reserve / U04 U06 U07','FR-03, FR-06','WEB-03, SC-06–08, WEB-06'),
 ('Both students / U01','UC-08, UC-09','Reservation, Sale','plan, cancel, confirm / U04 U06 U07','FR-08, FR-09','SC-09–11, SC-13–14, WEB-08–09'),
 ('Both students / U01','UC-01, UC-07','Account, Enquiry','verify, send, respond / U02','FR-01, FR-07','WEB-01, WEB-07'),
 ('Moderator, mentor / U01','UC-10','Reporting, AuditEvent, Sale','adoption / §4 projection','FR-10','WEB-10'),
 ('Future via U01','UC-11, UC-12','Conversation service, PaymentPort','Later project interfaces / §4','FR-11, FR-12','DEF-11, DEF-12'),
]
partitions = [
 ('Price','Parseable in-range text','Missing, malformed, excess precision, below or above bounds','P01–P15'),
 ('Condition','Integers 1–5','Out of bounds, fractional, missing or wrong type','C01–C10'),
 ('Text fields','Trimmed valid title, author and edition, optional valid/absent ISBN','Blank, overlong, wrong ISBN syntax','TX-01–04, WEB-02'),
 ('Eligibility','Verified student','Anonymous, failed or expired verification','SC-01, WEB-01'),
 ('Authorization','Verified owner, participant or role','Outsider, other owner or unauthorized moderator','SC-04–05, SC-09, M01'),
 ('Moderation','Authorized pending decision in policy','Wrong role/state/action, prohibited approval, absent rejection reason','M01–M10, SC-15'),
 ('Reservation','Eligible non-owner, Active and unclaimed','Owner, guest, unpublished or unavailable listing','SC-06–08, WEB-06'),
 ('Sale completion','Both original participants, accepted plan, time reached','Outsider, early or no plan, repeat, canceled reservation','SC-09–11, SC-13–14'),
]

results=json.loads((ROOT/'evidence'/'test_runs.json').read_text())['runs']['unseeded_post_fix']['cases']
by_case={r['id']:r for r in results}
metrics=json.loads((ROOT/'evidence'/'metrics.json').read_text())

def pretty(v):
    if v is None:
        return 'Absent'
    if v=='':
        return 'Empty text'
    if isinstance(v,str):
        return f'“{v}”'
    return str(v)

def price_result(result):
    return f'{result[0]} ({result[1]} paise)' if result[0]=='ok' else result[0]

def position_map():
    return [
        (f'Impact {i}',*[', '.join(r[0] for r in risk_rows if r[3]==p and r[4]==i) or '—'
                         for p in range(1,6)])
        for i in range(5,0,-1)
    ]

def tab(head,rows,weights=None):
    return ('table',[head,*rows],weights)

def prose(lines):
    return ('prose',lines)

wbs_print=[[r[0],r[1],r[2],r[3],r[4],r[5],r[6]] for r in WBS_ROWS]
cpm_print=[[r[0],r[1],r[2],r[3],r[4],r[5],r[6],r[7],f'{r[9]}–{r[10]}'] for r in CPM_ROWS[1:]]
blocks={
 'data_dictionary': tab(['Entity','Key fields','Rule and interpretation'],dictionary,[1.2,2.6,3.1]),
 'authorization': tab(['Action','Guest','Buyer','Seller','Moderator','Mentor'],authorization,[1.5,.7,1,1,1.3,1]),
 'business': tab(['ID','Rule','Statement'],RULES,[.65,1.15,5.3]),
 'functional':prose([
    (3,f'{i}  {label}',
     [shall,
      f'**Actor** {actor}. **Trigger** {trigger}. **Preconditions** {pre}.',
      f'**Alternate behavior** {alternate}',
      f'**Postcondition** {post}',
      f'**Priority** {priority}. **Use case** {uc}.',
      f'**Acceptance** {accept}',
      f'**Test IDs** {cases}.'])
    for i,label,actor,trigger,pre,shall,alternate,post,priority,uc,accept,cases,_ in FR]),
 'nonfunctional':prose([
    (3,f'{i}  {label}',
     [f'**Target** {target}',f'**Verification** {method}',
      f'**Threshold** {threshold}',f'**Priority** {priority}. **Test ID** {case}. **Status** Planned product verification.'])
    for i,label,target,method,threshold,priority,case,_ in NFR]),
 'moscow':tab(['Priority','Functional','Non-functional'],
    [[p,', '.join(r[0] for r in FR if r[8]==p) or '—',', '.join(r[0] for r in NFR if r[5]==p) or '—']
      for p in ('Must','Should','Could','Won’t this release')],[1.5,3,3]),
 'trace_print': tab(TRACE[0],TRACE[1:],[.95,1,1.25,.75,1.7,2.5]),
 'transitions':tab(['From','Event','To','Guard or effect'],TRANSITIONS,[1.1,.8,1.15,2.6]),
 'design_trace':tab(['Actors / view','Use cases','Classes or service','Operations / diagrams','Requirements','Tests'],design_trace,[1.05,1,1.1,1.6,1,1.45]),
 'wbs':('table',wbs_print,[.55,1.6,1,1,1,1.5,2.25]),
 'cpm':tab(['ID','Pred','Dur','ES','EF','LS','LF','Float','Leveled ES–EF'],cpm_print,[.75,1.6,.75,.65,.65,.65,.65,.75,1.3]),
 'critical':prose([(3,'Dependency-critical paths',
                   [*[' → '.join(p) for p in critical_paths],
                    'Zero-float tasks lie on at least one of these paths. Non-critical tasks are T03 (1 day), T05 (1 day) and T10 (1 day). The logical finish is the exclusive boundary at index 28, Week 6, Day 3 close.'])]),
 'resources':tab(RESOURCES[0],[[r[0],*[f'{v:.2f}' for v in r[1:6]],*r[6:]] for r in RESOURCES[1:]],[.6,1,1,1,1,.85,1.1,1.3]),
 'milestones':tab(['ID','Checkpoint','Boundary','Calendar','Evidence criterion'],
    [[key,l,s,point(s,True),e] for key,l,p,d,h,s,e in TASKS if not d],[.55,1.7,.8,1.2,3]),
 'budget':tab(['Allocation','INR','Basis'],[[r[0],f'₹{r[1]:,}',r[2]] for r in BUDGET_ROWS[1:]],[1.7,1,3.1]),
 'partitions':tab(['Input or decision','Valid','Invalid','Cases'],partitions,[1,1.45,2.2,1.1]),
 'price_decisions':tab(['ID','Present','Syntax','≤2 dp','Below','Above','Action','Test'],PRICE_DECISIONS,[.75,.75,.65,.65,.65,.65,1.55,1.3]),
 'mod_decisions':tab(['ID','Role','Pending','Action','Prohibited','Reason','Result','Test'],MOD_DECISIONS,[.65,.65,.75,.8,.8,.7,1.6,1.25]),
 'price_bva':tab(['Case','Input (₹)','Purpose','Expected','Actual','Status'],
     [[i,pretty(v),basis,price_result([s,p]),price_result(by_case[i]['actual']),by_case[i]['status']] for i,v,s,p,_,basis in PRICE],
     [.8,1.15,1.65,1.45,1.45,.7]),
 'condition_bva':tab(['Case','Input','Purpose','Expected valid','Actual valid','Status'],
     [[i,pretty(v),basis,str(expected),str(by_case[i]['actual']),by_case[i]['status']] for i,v,expected,basis in CONDITION],
     [.7,.85,2,1.15,1.15,.75]),
 'reference_results':tab(['Cases','Application','Expected / observed result','Status'],[
    ['TX-01–04','Listing field partitions','Accept complete fixture. Reject blank title, overlong edition and invalid ISBN.','4/4 pass'],
    ['M01–M10','Moderation decisions','Observed denial, wrong state, invalid action, prohibited block, publish decision and reasoned rejection match rules.','10/10 pass'],
    *[[r[0],r[-1],', '.join(r[3])+f'. Final state {r[4]}.',by_case[r[0]]['status']] for r in SCENARIOS]
 ],[.9,2,2.65,.8]),
 'product_tests':tab(['Case / requirement','Procedure','Expected','Status'],
     [[f'{i} / {req}',case,outcome,status] for i,req,case,outcome,status in PRODUCT],[1.05,2.85,2.55,.8]),
 'nfr_tests':tab(['Case / requirement','Planned procedure','Threshold','Actual'],[
     [f'{r[6]} / {r[0]}',r[3],r[4],'Pending'] for r in NFR],[1,3.25,2.1,.85]),
 'metrics':prose([
     (3,'Executed reference run',[
        f'{metrics["reference_passes"]}/{metrics["executed_local_cases"]} cases passed on the clean reference. The seeded pre-fix run returned one failure (SD-01, P06). Retest passed at the original boundary. The log includes confirmed actual values and exit codes.']),
     (3,'Defect density',[
        f'Defect density = confirmed defects / KLOC. Count only rules.py, the executed reference source, using its {metrics["counted_lines"]} nonblank, noncomment physical lines ({metrics["kloc"]:.3f} KLOC). The count includes imports and docstrings and excludes tests, baseline constants and builders. The clean reference run observed 0 real defects, so the observed density is 0 / {metrics["kloc"]:.3f} = 0 defects/KLOC.',
        f'Seeded variant demonstration uses the same size because one operator changed. SD-01 contributes 1 / {metrics["kloc"]:.3f} = {metrics["seeded_variant_defects_per_kloc"]:.2f} seeded defects/KLOC.']),
     (3,'Defect removal efficiency',[
        'DRE = pre-release removed / (pre-release removed + post-release defects) × 100%. The illustrative cohort closes at pilot day 30. SD-01 was removed in the demonstration before the illustrated release boundary. IE-01 represents one unique illustrated escape on pilot day 12. DRE = 1 / (1 + 1) × 100% = 50% for this demonstration cohort. Repeated detections of one defect do not add another defect.'])
 ]),
 'risk_matrix':tab(['Impact / P','1 Rare','2 Unlikely','3 Plausible','4 Likely','5 Expected'],position_map(),[1.1,1,1.2,1.5,1.05,1.1]),
 'risk_rank':tab(['Rank','Risk ID','Category','Owner','P','I','Exposure','Residual'],
    [[r[6],r[0],r[1],r[2],r[3],r[4],r[5],r[11]] for r in risk_rows],[.65,.85,1.7,1,.45,.45,.9,.85]),
 'risk_detail':prose([
    (3,f'{id_}  {category}',
     [f'**Owner** {owner}. **Exposure** {p} × {i} = {score}. **Rank** {rank}. **Residual** {residual}.',
      f'**Cause, event and effect** {cause}',
      f'**Trigger and cadence** {trigger} {cadence}.',
      f'**Response** {response}',
      f'**Contingency** {contingency}'])
    for id_,category,owner,p,i,score,rank,cause,trigger,response,contingency,residual,cadence in risk_rows]),
 'rmmm':prose([
    (3,f'{r[0]}  {r[1]} (rank {r[6]})',
     [f'**Mitigation** {r[9]}',
      f'**Monitoring** {r[2]} checks the threshold. {r[8]} Review cadence is {r[12].lower()}.',
      f'**Management** {r[10]}']) for r in risk_rows[:3]
 ]),
 'closure_checklist':tab(['Deliverable','Readiness criterion','Status'],[
     ['SRS','12 FRs, 8 measurable NFRs, rules, scope and traceability','Packaged. Real workshop open.'],
     ['UML','Seven diagrams, sources, exports and consistency notes','Packaged.'],
     ['Plan','WBS, CPM, staff allocation, four checkpoints and blackout','Packaged.'],
     ['Estimate','Supplied inputs intact and calculations reconcile','Packaged.'],
     ['QA','Local tests repeatable with evidence and planned product checks','Reference evidence packaged. Product checks open.'],
     ['Risk and closure','Ranked risk register, top-three RMMM and handover','Packaged. Pilot readiness open.'],
 ],[1,3.1,2]),
}

def markdown_table(rows):
    def line(data):
        return '| '+' | '.join(str(v).replace('|','\\|').replace('\n',' ') for v in data)+' |'
    return [line(rows[0]),line(['---']*len(rows[0])),*[line(row) for row in rows[1:]]]

def build(template,output):
    content=template.read_text(encoding='utf-8').splitlines()
    title=content[0][2:]
    doc=paper(title)
    title_block(doc,title)
    md=[content[0],'',f'{IDENTITY[0]}, Roll No. {IDENTITY[1]}',*IDENTITY[2:],'']
    pending=[]
    def flush():
        if pending:
            cells=lambda line:[v.strip() for v in line.strip('|').split('|')]
            rows=[cells(line) for i,line in enumerate(pending) if i!=1]
            table(doc,rows,[.9,2,1.45,2.2] if len(rows[0])==4 else None)
            pending.clear()
    for line in content[1:]:
        if line.startswith('|'):
            pending.append(line)
            md.append(line)
            continue
        flush()
        if line.startswith('{{') and line.endswith('}}'):
            key=line[2:-2]
            if key=='page_break':
                doc.add_page_break()
                md.append('')
                continue
            if key in FIGURES:
                if key.startswith('U') and not key.startswith('U01'):
                    doc.add_page_break()
                graphic(doc,key,FIGURES[key])
                md.extend((f'![{FIGURES[key]}](../diagrams/{key}.svg)',''))
                continue
            kind,*data=blocks[key]
            if kind=='table':
                table(doc,data[0],data[1])
                md.extend(markdown_table(data[0]))
            else:
                for level,heading,paragraphs in data[0]:
                    doc.add_heading(heading,level)
                    md.append('#'*level+' '+heading)
                    md.append('')
                    for paragraph in paragraphs:
                        para(doc,paragraph)
                        md.extend((paragraph,''))
        else:
            md.append(line)
            if line.startswith('#'):
                level,heading=line.split(' ',1)
                doc.add_heading(heading,len(level)-1)
            elif line.startswith('- '):
                para(doc,line[2:],'List Bullet')
            elif line:
                para(doc,line)
    flush()
    (ROOT/'sources'/template.name).write_text('\n'.join(md)+'\n',encoding='utf-8')
    doc.save(output)

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('--soffice',default='soffice')
    args=p.parse_args()
    titles=['01_SRS','02_UML_Package','03_Project_Plan','05_Test_Plan_and_Evidence','06_Risk_Register_and_Closure']
    with tempfile.TemporaryDirectory() as directory:
        temp=Path(directory)
        for name in titles:
            build(BASE/(name+'.md'), (temp if name.startswith('02') else ROOT)/(name+'.docx'))
        docs=[(temp if name.startswith('02') else ROOT)/(name+'.docx') for name in titles]
        run([args.soffice,f'-env:UserInstallation={str((temp/"lo").as_uri())}','--headless','--convert-to','pdf',
             '--outdir',str(ROOT),*map(str,docs)],check=True)
