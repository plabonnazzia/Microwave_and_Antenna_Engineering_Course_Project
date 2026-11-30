#!/usr/bin/env python3
"""Optional printable-report builder. Requires reportlab, not needed by CST tools.
Install: python -m pip install -r tools/requirements-report.txt
For full Unicode font coverage use --font-dir with DejaVuSans.ttf and DejaVuSans-Bold.ttf.
"""
import argparse
import html
import re
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak

ROOT = Path(__file__).resolve().parents[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--font-dir', type=Path, default=Path('/usr/share/fonts/truetype/dejavu'))
    args = ap.parse_args()
    font, bold = 'Helvetica', 'Helvetica-Bold'
    unicode_fonts = (args.font_dir/'DejaVuSans.ttf').exists() and (args.font_dir/'DejaVuSans-Bold.ttf').exists()
    if unicode_fonts:
        pdfmetrics.registerFont(TTFont('BodyFont', str(args.font_dir/'DejaVuSans.ttf')))
        pdfmetrics.registerFont(TTFont('BodyBold', str(args.font_dir/'DejaVuSans-Bold.ttf')))
        pdfmetrics.registerFontFamily('BodyFont', normal='BodyFont', bold='BodyBold', italic='BodyFont', boldItalic='BodyBold')
        font, bold = 'BodyFont', 'BodyBold'
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name='BodyTextCustom', fontName=font, fontSize=9.2, leading=14, spaceAfter=8))
    styles.add(ParagraphStyle(name='TitleCustom', fontName=bold, fontSize=22, leading=29, textColor=colors.HexColor('#142b43'), spaceAfter=18))
    styles.add(ParagraphStyle(name='HeadingCustom', fontName=bold, fontSize=13, leading=18, textColor=colors.HexColor('#145c7e'), spaceBefore=13, spaceAfter=8, keepWithNext=True))
    styles.add(ParagraphStyle(name='CellCustom', fontName=font, fontSize=7.5, leading=11))

    def fmt(text):
        if not unicode_fonts:
            for a,b in [('Ω','Ohm'),('ε','epsilon'),('α','alpha'),('−','-'),('…','...'),('×','x'),('—','-'),('–','-')]:
                text = text.replace(a,b)
        text = html.escape(text)
        text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', text)
        text = re.sub(r'`([^`]+)`', r'\1', text)
        text = re.sub(r'\*([^*]+)\*', r'<i>\1</i>', text)
        return text

    story = []
    def add_md(path):
        lines = path.read_text(encoding='utf-8').splitlines()
        buffer = []
        def flush():
            if buffer:
                story.append(Paragraph(fmt(' '.join(buffer)), styles['BodyTextCustom']))
                buffer.clear()
        i = 0
        while i < len(lines):
            line = lines[i].strip()
            if line.startswith('|'):
                flush(); rows=[]
                while i<len(lines) and lines[i].strip().startswith('|'):
                    vals=[v.strip() for v in lines[i].strip().strip('|').split('|')]
                    if not all(re.fullmatch(r'[-: ]+',v or '-') for v in vals):
                        rows.append([Paragraph(fmt(v),styles['CellCustom']) for v in vals])
                    i+=1
                if rows:
                    n=len(rows[0]);table=Table(rows,colWidths=[(A4[0]-94)/n]*n,repeatRows=1,hAlign='LEFT')
                    table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e4edf5')),('VALIGN',(0,0),(-1,-1),'TOP'),('GRID',(0,0),(-1,-1),.3,colors.HexColor('#bdcbd8')),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
                    story.extend([table,Spacer(1,10)])
                continue
            if not line:
                flush()
            elif line.startswith('# '):
                flush();story.append(Paragraph(fmt(line[2:]),styles['TitleCustom']))
            elif line.startswith('## '):
                flush();story.append(Paragraph(fmt(line[3:]),styles['HeadingCustom']))
            elif re.match(r'^\d+\.\s', line) or line.startswith('- '):
                flush();story.append(Paragraph(fmt(line),styles['BodyTextCustom']))
            else:
                buffer.append(line)
            i+=1
        flush()

    add_md(ROOT/'docs/REPORT.md')
    story.append(PageBreak())
    add_md(ROOT/'docs/TECHNICAL_REVIEW_AND_RECONSTRUCTION.md')
    def footer(canvas,doc):
        canvas.saveState();canvas.setStrokeColor(colors.HexColor('#cbd6e1'))
        canvas.line(47,43,A4[0]-47,43);canvas.setFont(font,7)
        canvas.drawString(47,30,'MICROSTRIP ANTENNA DESIGN | Technical Report')
        canvas.drawRightString(A4[0]-47,30,str(doc.page));canvas.restoreState()
    doc=SimpleDocTemplate(str(ROOT/'docs/TECHNICAL_REPORT.pdf'),pagesize=A4,rightMargin=47,leftMargin=47,topMargin=46,bottomMargin=58,title='Sub-GHz Microstrip Antenna Modeling and Reconstruction Study',author='')
    doc.build(story,onFirstPage=footer,onLaterPages=footer)
    print('Created docs/TECHNICAL_REPORT.pdf')


if __name__=='__main__':
    main()
