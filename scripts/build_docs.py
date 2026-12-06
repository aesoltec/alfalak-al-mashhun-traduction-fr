import os, glob, re
from docx import Document
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_CENTER

base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
trad = os.path.join(base, 'traduction')
out = os.path.join(base, 'exports')
os.makedirs(out, exist_ok=True)
files = sorted(glob.glob(os.path.join(trad, 'partie*.md')))

def md_to_blocks(text):
    blocks = []
    for line in text.splitlines():
        line = line.rstrip()
        if not line:
            blocks.append(('blank',''))
        elif line.startswith('# '):
            blocks.append(('h1', line[2:].strip()))
        elif line.startswith('## '):
            blocks.append(('h2', line[3:].strip()))
        elif line.startswith('### '):
            blocks.append(('h3', line[4:].strip()))
        elif line.startswith('- '):
            blocks.append(('li', line[2:].strip()))
        elif line.startswith('|'):
            blocks.append(('p', line))
        elif line.startswith('>'):
            blocks.append(('quote', line[1:].strip()))
        else:
            blocks.append(('p', line))
    return blocks

def build_docx(files, outpath):
    doc = Document()
    for i, fp in enumerate(files):
        text = open(fp, encoding='utf-8').read()
        for kind, val in md_to_blocks(text):
            if kind == 'h1': doc.add_heading(val, level=1)
            elif kind == 'h2': doc.add_heading(val, level=2)
            elif kind == 'h3': doc.add_heading(val, level=3)
            elif kind == 'li': doc.add_paragraph(val, style='List Bullet')
            elif kind == 'quote': doc.add_paragraph(val, style='Intense Quote')
            elif kind == 'blank': doc.add_paragraph('')
            else: doc.add_paragraph(val)
        if i < len(files)-1:
            doc.add_page_break()
    doc.save(outpath)

def build_pdf(files, outpath):
    doc = SimpleDocTemplate(outpath, pagesize=A4, rightMargin=2*cm,leftMargin=2*cm,topMargin=2*cm,bottomMargin=2*cm)
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name='C', parent=styles['Title'], alignment=TA_CENTER, fontSize=14, leading=16, spaceAfter=12))
    story = []
    def esc(s):
        return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
    for i, fp in enumerate(files):
        text = open(fp, encoding='utf-8').read()
        for kind, val in md_to_blocks(text):
            v = esc(val)
            v = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', v)
            v = re.sub(r'\*(.+?)\*', r'<i>\1</i>', v)
            try:
                if kind == 'h1': story.append(Paragraph(v, styles['C']))
                elif kind == 'h2': story.append(Paragraph(v, styles['Heading2']))
                elif kind == 'h3': story.append(Paragraph(v, styles['Heading3']))
                elif kind == 'li': story.append(Paragraph('• '+v, styles['Normal']))
                elif kind == 'quote': story.append(Paragraph('<i>'+v+'</i>', styles['Normal']))
                elif kind == 'blank': story.append(Spacer(1, 0.2*cm))
                else: story.append(Paragraph(v, styles['Normal']))
            except Exception:
                story.append(Paragraph(esc(val), styles['Normal']))
        if i < len(files)-1:
            story.append(PageBreak())
    doc.build(story)

if __name__ == '__main__':
    build_docx(files, os.path.join(out, 'alfalak-almashhun-traduction-partielle.docx'))
    build_pdf(files, os.path.join(out, 'alfalak-almashhun-traduction-partielle.pdf'))
    print('built', len(files), 'files')
