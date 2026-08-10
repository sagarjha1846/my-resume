"""Build ATS-friendly resume and cover letter PDFs (single column, no tables/graphics)."""
import os
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable

OUT = os.path.dirname(os.path.abspath(__file__))

NAME = ParagraphStyle('name', fontName='Helvetica-Bold', fontSize=17, leading=20, spaceAfter=2)
CONTACT = ParagraphStyle('contact', fontName='Helvetica', fontSize=9, leading=12, spaceAfter=6)
H = ParagraphStyle('h', fontName='Helvetica-Bold', fontSize=10.5, leading=13, spaceBefore=8, spaceAfter=2)
ROLE = ParagraphStyle('role', fontName='Helvetica-Bold', fontSize=10, leading=13, spaceBefore=5)
META = ParagraphStyle('meta', fontName='Helvetica-Oblique', fontSize=9, leading=11, spaceAfter=2)
BULLET = ParagraphStyle('bullet', fontName='Helvetica', fontSize=9.3, leading=12,
                        leftIndent=12, bulletIndent=2, spaceAfter=1.5)
BODY = ParagraphStyle('body', fontName='Helvetica', fontSize=9.3, leading=12.4, spaceAfter=4)
LETTER_BODY = ParagraphStyle('lb', fontName='Helvetica', fontSize=10.2, leading=14.4,
                             spaceAfter=8, alignment=TA_JUSTIFY)


def rule():
    return HRFlowable(width='100%', thickness=0.6, color='#000000', spaceBefore=1, spaceAfter=3)


def build_resume(path, header, summary, skills, experience, projects, education):
    doc = SimpleDocTemplate(path, pagesize=LETTER, topMargin=0.5 * inch, bottomMargin=0.5 * inch,
                            leftMargin=0.62 * inch, rightMargin=0.62 * inch,
                            title='Sagar Jha - Resume', author='Sagar Jha')
    f = [Paragraph(header['name'], NAME), Paragraph(header['contact'], CONTACT)]

    f += [Paragraph('PROFESSIONAL SUMMARY', H), rule(), Paragraph(summary, BODY)]

    f += [Paragraph('TECHNICAL SKILLS', H), rule()]
    for label, vals in skills:
        f.append(Paragraph('<b>%s:</b> %s' % (label, vals), BULLET, bulletText='•'))

    f += [Paragraph('PROFESSIONAL EXPERIENCE', H), rule()]
    for job in experience:
        f.append(Paragraph(job['title'], ROLE))
        f.append(Paragraph('%s | %s | %s' % (job['company'], job['location'], job['dates']), META))
        for b in job['bullets']:
            f.append(Paragraph(b, BULLET, bulletText='•'))

    if projects:
        f += [Paragraph('PROJECTS', H), rule()]
        for p in projects:
            f.append(Paragraph('%s (%s)' % (p['name'], p['dates']), ROLE))
            for b in p['bullets']:
                f.append(Paragraph(b, BULLET, bulletText='•'))

    f += [Paragraph('EDUCATION', H), rule(), Paragraph(education, BODY)]
    doc.build(f)
    return path


def build_letter(path, header, date_line, recipient, paragraphs, signoff):
    doc = SimpleDocTemplate(path, pagesize=LETTER, topMargin=0.7 * inch, bottomMargin=0.7 * inch,
                            leftMargin=0.85 * inch, rightMargin=0.85 * inch,
                            title='Sagar Jha - Cover Letter', author='Sagar Jha')
    f = [Paragraph(header['name'], NAME), Paragraph(header['contact'], CONTACT), Spacer(1, 8),
         Paragraph(date_line, BODY), Paragraph(recipient, BODY), Spacer(1, 6)]
    for p in paragraphs:
        f.append(Paragraph(p, LETTER_BODY))
    f.append(Spacer(1, 6))
    f.append(Paragraph(signoff, BODY))
    doc.build(f)
    return path
