"""Compile the six assessed groups and compliance appendix into a bookmarked PDF."""
from io import BytesIO
from pathlib import Path
import argparse
from tempfile import TemporaryDirectory
from subprocess import run

from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Link
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

from documents import ROOT, IDENTITY, paper, title_block, table, para, NAVY, TEAL


def render_appendix(source,dest,soffice,widths):
    lines=source.read_text(encoding='utf-8').splitlines()
    title=lines[0][2:]
    doc=paper(title)
    title_block(doc,title)
    rows=[]
    section_started=False
    def push_table():
        if rows:
            table(doc,[rows[0],*rows[2:]],widths if len(widths)==len(rows[0]) else [2.35,1.2,1.2,1.2])
            rows.clear()
    for line in lines[1:]:
        if line.startswith('|'):
            rows.append([item.strip().replace('`','') for item in line.strip('|').split('|')])
            continue
        push_table()
        if line.startswith('## '):
            section_started=True
            doc.add_heading(line[3:],1)
        elif line and section_started:
            para(doc,line)
    push_table()
    file=dest/(source.stem+'.docx')
    doc.save(file)
    run([soffice,f'-env:UserInstallation={(dest/"LO").as_uri()}','--headless',
         '--convert-to','pdf','--outdir',str(dest),str(file)],check=True)
    return file.with_suffix('.pdf')


def create_cover(entries, positions, fonts):
    pdfmetrics.registerFont(TTFont('ThriftRegular',str(fonts/'Arial.ttf')))
    pdfmetrics.registerFont(TTFont('ThriftBold',str(fonts/'Arial Bold.ttf')))
    buffer=BytesIO()
    c=canvas.Canvas(buffer,pagesize=A4)
    width,height=A4
    c.setFillColor(HexColor('#EEF5F3'))
    c.rect(0,height-350,width,350,stroke=0,fill=1)
    c.setFillColor(HexColor('#'+TEAL))
    c.setFont('ThriftBold',11)
    c.drawString(54,height-65,'CASE STUDY 72')
    c.setFont('ThriftBold',43)
    c.setFillColor(HexColor('#'+NAVY))
    c.drawString(52,height-119,'ThriftKart')
    c.setFont('ThriftRegular',17)
    c.drawString(54,height-154,'Second-Hand Textbook Marketplace')
    c.drawString(54,height-177,'for College Students')
    c.setFont('ThriftBold',13)
    c.drawString(54,height-232,IDENTITY[0])
    c.setFont('ThriftRegular',11)
    for index,line in enumerate([f'Roll No. {IDENTITY[1]}',*IDENTITY[2:]]):
        c.drawString(54,height-253-18*index,line)
    c.setFont('ThriftBold',15)
    c.drawString(54,height-391,'Contents')
    links=[]
    for index,((label,_),page) in enumerate(zip(entries,positions)):
        y=height-429-index*34
        c.setStrokeColor(HexColor('#C6D9DE'))
        c.setLineWidth(.45)
        c.line(54,y-11,width-54,y-11)
        c.setFont('ThriftRegular',11)
        c.drawString(54,y,label)
        c.drawRightString(width-54,y,str(page+1))
        links.append((page,(53,y-8,width-52,y+13)))
    c.setFont('ThriftRegular',9)
    c.setFillColor(HexColor('#496171'))
    c.drawString(54,62,'The workbook, editable sources and run evidence are included in the submission ZIP.')
    c.drawRightString(width-54,36,'1')
    c.showPage()
    c.save()
    buffer.seek(0)
    return buffer,links

def footer_number(i):
    buffer=BytesIO()
    c=canvas.Canvas(buffer,pagesize=A4)
    c.setFillColor(HexColor('#496171'))
    c.setFont('ThriftRegular',8)
    c.drawRightString(A4[0]-54,A4[1]-30,f'Compilation  {i}')
    c.save()
    buffer.seek(0)
    return PdfReader(buffer).pages[0]

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--soffice',default='soffice')
    parser.add_argument('--font-dir',type=Path,default=Path('/System/Library/Fonts/Supplemental'))
    args=parser.parse_args()
    with TemporaryDirectory() as work:
        path=Path(work)
        estimate=render_appendix(ROOT/'04_Estimation_Notes.md',path,args.soffice,[2.6,2.3,1.35,1.2])
        compliance=render_appendix(ROOT/'00_Case_Study_and_Compliance_Matrix.md',path,args.soffice,[2.2,3.2,2])
        entries=[
            ('01  Software Requirements Specification',ROOT/'01_SRS.pdf'),
            ('02  UML Design Package',ROOT/'02_UML_Package.pdf'),
            ('03  Project Plan',ROOT/'03_Project_Plan.pdf'),
            ('04  Estimation and Schedule Notes',estimate),
            ('05  Test Plan and Evidence',ROOT/'05_Test_Plan_and_Evidence.pdf'),
            ('06  Risk Register and Closure',ROOT/'06_Risk_Register_and_Closure.pdf'),
            ('Appendix  Case Study and Compliance Matrix',compliance),
        ]
        positions=[]
        page=1
        for _,file in entries:
            positions.append(page)
            page+=len(PdfReader(file).pages)
        cover,links=create_cover(entries,positions,args.font_dir)
        writer=PdfWriter()
        writer.add_page(PdfReader(cover).pages[0])
        writer.add_outline_item('Cover and contents',0)
        for label,file in entries:
            writer.append(file,outline_item=label,import_outline=True)
        for p,rect in links:
            writer.add_annotation(0,Link(rect=rect,target_page_index=p))
        for i,p in enumerate(writer.pages[1:],2):
            p.merge_page(footer_number(i))
        writer.add_metadata({'/Title':'ThriftKart — Case Study 72 Academic Submission',
                            '/Author':IDENTITY[0],'/Subject':IDENTITY[2]+' — '+IDENTITY[3]})
        with (ROOT/'08_Combined_Submission.pdf').open('wb') as out:
            writer.write(out)
        print(f'{len(writer.pages)} pages. Seven linked entries and section bookmarks.')
