"""Verify content, saved formats and package inventory."""
import argparse
import csv
from collections import Counter
import json
import math
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from zipfile import ZipFile, ZIP_DEFLATED

from model import *
from test_data import *

PDFS = ['01_SRS','02_UML_Package','03_Project_Plan','05_Test_Plan_and_Evidence',
        '06_Risk_Register_and_Closure','08_Combined_Submission']
DOCS = [n for n in PDFS if n[:2] in ('01','03','05','06')]
EXPECTED_FIGURES = [
    'U01_Use_Cases','U02_Class','U03_List_a_Book','U04_Complete_a_Sale',
    'U05_Listing_Activity','U06_Purchase_Activity','U07_Listing_State',
    'P01_Dependency_Network','P02_Gantt',
]
WORKBOOK='04_Estimation_and_Schedule.xlsx'

def read_json(relative):
    return json.loads((ROOT/relative).read_text())

def write_json(relative,data):
    (ROOT/relative).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')

def verify_logic():
    srs=(ROOT/'sources'/'01_SRS.md').read_text()
    for prefix,count,requirements in [('FR',12,FR),('NFR',8,NFR)]:
        expected=[f'{prefix}-{i:02d}' for i in range(1,count+1)]
        found=re.findall(fr'^### ({prefix}-\d\d)\s',srs,re.M)
        assert [r[0] for r in requirements]==expected==found, (prefix,found)
    data=read_json('sources/test_cases.json')
    local={r['id']:r for r in data['local_cases']}
    product={r['id']:r for r in data['product_cases']}
    assert len(local)==sum(map(len,[PRICE,CONDITION,TEXT,MODERATION,SCENARIOS]))
    assert len(product)==len(PRODUCT)+len(NFR)
    all_cases=set(local)|set(product)
    for req in FR:
        cases=req[11].split()
        assert cases and set(cases)<=all_cases
        assert (req[8]=='Won’t this release')==all(i in product and product[i]['status']=='Deferred' for i in cases)
        assert req[9] in (ROOT/'diagrams'/'U01_Use_Cases.svg').read_text()
    assert set(local) <= set(' '.join(req[11] for req in FR).split())
    for req in NFR:
        test=product[req[6]]
        assert test['requirement']==req[0] and test['procedure']==req[3] and test['expected']==req[4]
        assert test['status']=='Planned' and test['actual'] is None
    tests=read_json('evidence/test_runs.json')['runs']
    before=tests['seeded_pre_fix']['cases']
    after=tests['unseeded_post_fix']['cases']
    assert set(r['id'] for r in after)==set(local)
    assert [r['id'] for r in before if r['status']=='FAIL']==['P06']
    assert all(r['status']=='PASS' for r in after)
    assert set(row[-2] for row in PRICE)==set(row[0] for row in PRICE_DECISIONS)
    assert set(row[-1] for row in MODERATION)==set(row[0] for row in MOD_DECISIONS)

    uml=(ROOT/'sources'/'02_UML_Package.md').read_text()
    for src,event,to,guard in TRANSITIONS:
        assert f'| {src} | {event} | {to} | {guard} |' in uml
    for _,event,_,_ in TRANSITIONS:
        assert '>'+event+'<' in (ROOT/'diagrams'/'U07_Listing_State.svg').read_text()
    for key in ids:
        es,ef=early[key]
        ls,lf=late[key]
        assert es==max([early[parent][1] for parent in pred[key]],default=0)
        assert lf==min([late[child][0] for child in succ[key]],default=28)
        assert ef==es+dur[key] and ls==lf-dur[key] and ls-es==lf-ef>=0
    assert sum(r.count('◆') for r in GANTT[1:])==4
    assert len(critical_paths)==2 and {k for path in critical_paths for k in path}=={
        k for k in ids if early[k][0]==late[k][0]}
    assert sum(row[5] for row in RESOURCES[1:] if row[0] in EXAMS)==0
    assert sum(row[5] for row in RESOURCES[1:])==174
    assert [r[0] for r in risk_rows[:3]]==['RK-01','RK-02','RK-03']
    with (ROOT/'evidence'/'defects.csv').open(newline='') as file:
        defect_rows={row['ID']:row for row in csv.DictReader(file)}
    assert set(defect_rows)=={'SD-01','IE-01'}
    assert defect_rows['SD-01']['Provenance']=='Seeded defect'
    assert defect_rows['IE-01']['Provenance']=='Illustrative escape'
    metrics=read_json('evidence/metrics.json')
    assert metrics['illustrative_dre_percent']==50 and metrics['empirical_dre_percent'] is None
    content=(ROOT/metrics['size_source']).read_text().splitlines()
    assert metrics['counted_lines']==sum(bool(x.strip() and not x.lstrip().startswith('#')) for x in content)
    assert metrics['confirmed_observed_real_defects']==metrics['observed_real_defects_per_kloc']==0
    return {
        'functional_requirements':len(FR),'nonfunctional_requirements':len(NFR),
        'all_requirement_testing_and_deferred_links_exist':True,
        'ref_scenarios_tested':len(SCENARIOS),'passing_reference_checks':len(after),
        'price_decision_rules_covered':len(PRICE_DECISIONS),'moderation_decision_rules_covered':len(MOD_DECISIONS),
        'supplied_estimates_unchanged':True,'listed_state_transitions_checked':len(TRANSITIONS),
        'zero_duration_milestones':4,'dependency_critical_paths':len(critical_paths),
        'dependency_finish_workdays':28,'leveled_finish_workdays':31,
        'daily_and_weekly_staff_limits_checked':True,'exam_project_hours':0,'ranked_risks':len(RISKS),
        'seeded_mutation_detected_and_retested':True,'empirical_dre':'Unavailable',
        'workshop_evidence':'Simulated record and proposed agenda',
        'adoption_evidence':'Targets and measurement design',
    }

def verify_formats():
    import pdfplumber
    from pypdf import PdfReader
    from docx import Document
    from openpyxl import load_workbook
    from PIL import Image
    sizes={}
    for name in PDFS:
        path=ROOT/(name+'.pdf')
        assert path.read_bytes()[:5]==b'%PDF-'
        reader=PdfReader(path)
        sizes[name]=len(reader.pages)
        assert len(reader.pages)>0
        if name=='08_Combined_Submission':
            assert len(reader.outline)>=8 and len(reader.pages[0]['/Annots'])==7
        with pdfplumber.open(path) as pdf:
            for page in pdf.pages:
                assert abs(page.width-595.28)<1 and abs(page.height-841.89)<1
                text=page.extract_text() or ''
                assert '�' not in text, (name,page.page_number)
                assert len(text)>=65 or len(page.images)>0,(name,page.page_number,'empty')
                assert all(char['x0']>=0 and char['x1']<=page.width+0.1 and char['top']>=0 and char['bottom']<=page.height+0.1
                           for char in page.chars),(name,page.page_number,'overflow')
            if name in ('01_SRS','03_Project_Plan','05_Test_Plan_and_Evidence','08_Combined_Submission'):
                assert any('₹' in (page.extract_text() or '') for page in pdf.pages),name
    for name in DOCS:
        doc=Document(ROOT/(name+'.docx'))
        assert any(IDENTITY[1] in p.text for p in doc.paragraphs)
        assert len(doc.tables)>0 and len(doc.paragraphs)>25
    for name in EXPECTED_FIGURES:
        svg=ET.parse(ROOT/'diagrams'/(name+'.svg')).getroot()
        with Image.open(ROOT/'diagrams'/(name+'.png')) as img:
            assert img.format=='PNG' and img.size==(2*int(svg.attrib['width']),2*int(svg.attrib['height']))
            img.verify()

    formulas=load_workbook(ROOT/WORKBOOK)
    cached=load_workbook(ROOT/WORKBOOK,data_only=True)
    assert len(cached.sheetnames)==14
    assert formulas.calculation.calcMode=='autoNoTable'
    assert all(formulas[name].freeze_panes for name in formulas.sheetnames[1:])
    assert len(formulas['Inputs'].data_validations.dataValidation)==2
    assert not any(cell.data_type=='e' for sheet in cached for row in sheet for cell in row)
    for i,expected in enumerate([24.5,147,2.45,86,12,12,15,125,49,174,29,28,31,'Week 7, Day 1',25000,125000],6):
        actual=cached['Summary'][f'C{i}'].value
        assert actual==expected if isinstance(expected,str) else math.isclose(actual,expected)
        assert formulas['Summary'][f'C{i}'].data_type=='f'
    for r,i in enumerate(ids,6):
        es,ef=early[i]
        ls,lf=late[i]
        a,b=active[i]
        assert [cached['CPM'][f'{column}{r}'].value for column in 'EFGHIKL']==[es,ef,ls,lf,ls-es,a,b]
        assert cached['WBS'][f'F{r}'].value==WBS_ROWS[r-5][4]
    for rownum,r in enumerate(daily,6):
        for col,value in enumerate(r,4):
            assert math.isclose(cached['Daily allocation'].cell(rownum,col).value,value,abs_tol=1e-8)
    assert [cached['Risks'][f'H{i}'].value for i in range(6,17)]==list(range(1,12))
    assert sum(cell.value=='◆' for row in cached['Gantt'] for cell in row)==4
    assert all(cell.value=='×' for row in cached['Gantt']['N6:O20'] for cell in row)
    return {'pdf_page_counts':sizes,'all_pdf_pages_a4':True,'pdf_characters_inside_pages':True,
            'rupee_text_recovered_from_pdf':True,'editable_docx_opened':len(DOCS),
            'svg_png_pairs_checked':len(EXPECTED_FIGURES),'workbook_sheet_count':len(cached.sheetnames),
            'cached_workbook_errors':0,'saved_workbook_matches_independent_calculation':True,
            'combined_clickable_contents_links':7,'combined_bookmarks':True}

def package():
    candidates=sorted(path for path in ROOT.rglob('*') if path.is_file())
    files=[path for path in candidates if all(
        not token.startswith('.') and token not in ('__pycache__','node_modules') and not token.endswith(('.pyc','.ndjson','.zip'))
        for token in path.relative_to(ROOT).parts)]
    required={'README.md','00_Case_Study_and_Compliance_Matrix.md','04_Estimation_Notes.md',WORKBOOK,
              *[x+'.pdf' for x in PDFS],*[x+'.docx' for x in DOCS],
              'evidence/format_checks.json','evidence/validation.json','evidence/visual_review.md',
              'reference_implementation/rules.py','sources/Risk_Register.csv','sources/test_cases.json'}
    assert required <= {path.relative_to(ROOT).as_posix() for path in files}
    archive=ROOT.parent/'ThriftKart_Submission.zip'
    pending=archive.with_suffix('.tmp')
    with ZipFile(pending,'w',ZIP_DEFLATED,compresslevel=8) as z:
        for path in files:
            z.write(path,Path(ROOT.name)/path.relative_to(ROOT))
    with ZipFile(pending) as z:
        assert z.testzip() is None
        assert len(z.namelist())==len(files)
        for path in files:
            entry=(Path(ROOT.name)/path.relative_to(ROOT)).as_posix()
            assert z.read(entry)==path.read_bytes(),entry
    pending.replace(archive)
    return len(files)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--package',action='store_true')
    args=parser.parse_args()
    logic=verify_logic()
    formats=verify_formats()
    write_json('evidence/validation.json',logic)
    write_json('evidence/format_checks.json',formats)
    if args.package:
        print(f'ZIP verified against {package()} workspace files.')
    print(json.dumps({'logic':logic,'formats':formats},indent=2))
