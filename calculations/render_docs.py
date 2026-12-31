"""Render the authored Markdown reports to editable Word and PDF files."""
from pathlib import Path
import re, sys
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]

def rtl_paragraph(p):
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    ppr = p._p.get_or_add_pPr()
    bidi = OxmlElement('w:bidi'); bidi.set(qn('w:val'), '1'); ppr.append(bidi)

def set_run(run, size=10.5, bold=False, color=None):
    run.font.name = 'Times New Roman'
    run._element.rPr.rFonts.set(qn('w:ascii'), 'Times New Roman')
    run._element.rPr.rFonts.set(qn('w:hAnsi'), 'Times New Roman')
    run._element.rPr.rFonts.set(qn('w:cs'), 'Arial')
    run.font.size = Pt(size); run.bold = bold
    if color: run.font.color.rgb = RGBColor(*color)

def set_cell_shading(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr(); shd = OxmlElement('w:shd'); shd.set(qn('w:fill'), fill); tcPr.append(shd)

def add_page_field(p):
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run('SAWES  |  ')
    fld = OxmlElement('w:fldSimple'); fld.set(qn('w:instr'), 'PAGE'); p._p.append(fld)

def inline(p, text, rtl=False):
    # Simple emphasis and code spans; hyperlinks stay readable as full URLs.
    parts = re.split(r'(\*\*.*?\*\*|`.*?`)', text)
    for part in parts:
        if not part: continue
        bold = part.startswith('**') and part.endswith('**')
        code = part.startswith('`') and part.endswith('`')
        value = part[2:-2] if bold or code else part
        run = p.add_run(value); set_run(run, bold=bold)
        if code: run.font.name = 'Consolas'; run._element.rPr.rFonts.set(qn('w:ascii'), 'Consolas')
    if rtl: rtl_paragraph(p)

def parse_table(lines):
    rows=[]
    for line in lines:
        cells=[c.strip() for c in line.strip().strip('|').split('|')]
        if all(re.fullmatch(r':?-{3,}:?',c.replace(' ','')) for c in cells): continue
        rows.append(cells)
    return rows

def render(md_path: Path, docx_path: Path, rtl=False):
    lines=md_path.read_text(encoding='utf-8').splitlines()
    doc=Document(); sec=doc.sections[0]
    sec.top_margin=Inches(.7); sec.bottom_margin=Inches(.7); sec.left_margin=Inches(.8); sec.right_margin=Inches(.8)
    styles=doc.styles
    for style_name in ['Normal','Title','Heading 1','Heading 2','Heading 3']:
        s=styles[style_name]; s.font.name='Times New Roman'; s._element.rPr.rFonts.set(qn('w:ascii'),'Times New Roman'); s._element.rPr.rFonts.set(qn('w:hAnsi'),'Times New Roman'); s._element.rPr.rFonts.set(qn('w:cs'),'Arial')
    styles['Normal'].font.size=Pt(10.5); styles['Normal'].paragraph_format.space_after=Pt(5)
    styles['Heading 1'].font.size=Pt(15); styles['Heading 1'].font.color.rgb=RGBColor(31,78,121)
    styles['Heading 2'].font.size=Pt(12); styles['Heading 2'].font.color.rgb=RGBColor(31,78,121)
    styles['Title'].font.size=Pt(19); styles['Title'].font.color.rgb=RGBColor(31,78,121)
    add_page_field(sec.footer.paragraphs[0])
    i=0; first=True
    while i<len(lines):
        line=lines[i].strip()
        if not line: i+=1; continue
        if line == '<!-- PAGEBREAK -->':
            doc.add_page_break(); i+=1; continue
        if line.startswith('|'):
            table_lines=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                table_lines.append(lines[i].strip()); i+=1
            rows=parse_table(table_lines)
            if rows:
                cols=max(map(len,rows)); table=doc.add_table(rows=0, cols=cols); table.alignment=WD_TABLE_ALIGNMENT.CENTER; table.style='Table Grid'
                if rtl:
                    tblPr=table._tbl.tblPr; bid=OxmlElement('w:bidiVisual'); bid.set(qn('w:val'),'1'); tblPr.append(bid)
                for ridx,row in enumerate(rows):
                    tr=table.add_row()._tr
                    if ridx==0:
                        trPr=tr.get_or_add_trPr(); repeat=OxmlElement('w:tblHeader'); repeat.set(qn('w:val'),'true'); trPr.append(repeat)
                    cant=OxmlElement('w:cantSplit'); tr.get_or_add_trPr().append(cant)
                    cells=table.rows[-1].cells
                    for j,cell in enumerate(cells):
                        val=row[j] if j<len(row) else ''
                        cell.text=''; p=cell.paragraphs[0]
                        if rtl: rtl_paragraph(p)
                        inline(p,val,rtl)
                        cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
                        if ridx==0: set_cell_shading(cell,'D9EAF7')
                        for run in p.runs:
                            run.font.size=Pt(8.5)
                            if ridx==0: run.bold=True
                doc.add_paragraph()
            continue
        if line.startswith('# '):
            p=doc.add_paragraph(style='Title' if first else 'Heading 1'); first=False; inline(p,line[2:],rtl)
        elif line.startswith('## '):
            p=doc.add_paragraph(style='Heading 1'); inline(p,line[3:],rtl)
        elif line.startswith('### '):
            p=doc.add_paragraph(style='Heading 2'); inline(p,line[4:],rtl)
        elif line.startswith('---'):
            i+=1; continue
        elif re.match(r'^[-*] ',line):
            p=doc.add_paragraph(style='List Bullet'); inline(p,line[2:],rtl)
        elif re.match(r'^\d+\. ',line):
            p=doc.add_paragraph(style='List Number'); inline(p,re.sub(r'^\d+\. ','',line),rtl)
        else:
            p=doc.add_paragraph(); inline(p,line,rtl)
        i+=1
    doc.core_properties.title=md_path.stem.replace('_',' ')
    doc.core_properties.author='SAWES portfolio study'
    doc.save(docx_path)

if __name__=='__main__':
    report=ROOT/'09_Engineering_Reports'/'SAWES_Preliminary_Electrical_Study.md'
    render(report,ROOT/'09_Engineering_Reports'/'SAWES_Preliminary_Electrical_Study.docx',rtl=False)
    private=ROOT/'12_Private_Learning_Report'/'SAWES_Arabic_Learning_Guide.md'
    render(private,ROOT/'12_Private_Learning_Report'/'SAWES_Arabic_Learning_Guide.docx',rtl=True)
    print('Created technical and private learning DOCX files.')
