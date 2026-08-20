# -*- coding: utf-8 -*-
"""Render ATS-friendly single-column PDFs (no tables, columns, icons, graphics,
headers or footers) for each tailored resume and cover letter."""
import os, sys, re
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import CONTACT, EDUCATION, JOBS

OUT = sys.argv[1]

NAME = ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=16, leading=19,
                      spaceAfter=3)
CONTACTS = ParagraphStyle("contact", fontName="Helvetica", fontSize=9, leading=12)
HEAD = ParagraphStyle("head", fontName="Helvetica-Bold", fontSize=10.5, leading=13,
                      spaceBefore=9, spaceAfter=2)
BODY = ParagraphStyle("body", fontName="Helvetica", fontSize=9.3, leading=12.2,
                      alignment=TA_JUSTIFY)
ROLE = ParagraphStyle("role", fontName="Helvetica-Bold", fontSize=9.8, leading=12.5,
                      spaceBefore=6)
META = ParagraphStyle("meta", fontName="Helvetica-Oblique", fontSize=9, leading=11.5,
                      spaceAfter=2)
BUL = ParagraphStyle("bul", fontName="Helvetica", fontSize=9.3, leading=12.2,
                     leftIndent=11, bulletIndent=1, spaceAfter=1.5)
LETTER_BODY = ParagraphStyle("lb", fontName="Helvetica", fontSize=10.2, leading=14.5,
                             spaceAfter=9)


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def rule():
    return HRFlowable(width="100%", thickness=0.6, color="#000000",
                      spaceBefore=1, spaceAfter=4)


def header(story):
    story.append(Paragraph(esc(CONTACT["name"]), NAME))
    story.append(Paragraph(esc(CONTACT["line1"]), CONTACTS))
    story.append(Paragraph(esc(CONTACT["line2"]), CONTACTS))


def build_resume(job, path):
    doc = SimpleDocTemplate(path, pagesize=LETTER,
                            leftMargin=0.62 * inch, rightMargin=0.62 * inch,
                            topMargin=0.55 * inch, bottomMargin=0.5 * inch,
                            title="Sagar Jha - Resume", author="Sagar Jha",
                            subject="%s - %s" % (job["role"], job["company"]))
    s = []
    header(s)

    s.append(Paragraph("PROFESSIONAL SUMMARY", HEAD)); s.append(rule())
    s.append(Paragraph(esc(job["summary"]), BODY))

    s.append(Paragraph("TECHNICAL SKILLS", HEAD)); s.append(rule())
    for label, items in job["skills"]:
        s.append(Paragraph("<b>%s:</b> %s" % (esc(label), esc(items)), BODY))
        s.append(Spacer(1, 1.5))

    s.append(Paragraph("PROFESSIONAL EXPERIENCE", HEAD)); s.append(rule())
    for emp, bullets in job["experience"]:
        s.append(Paragraph("%s | %s" % (esc(emp["title"]), esc(emp["company"])), ROLE))
        s.append(Paragraph("%s | %s" % (esc(emp["loc"]), esc(emp["dates"])), META))
        for b in bullets:
            s.append(Paragraph(esc(b), BUL, bulletText="-"))

    s.append(Paragraph("PROJECTS", HEAD)); s.append(rule())
    for title, tech, bullets in job["projects"]:
        s.append(Paragraph("%s | %s" % (esc(title), esc(tech)), ROLE))
        for b in bullets:
            s.append(Paragraph(esc(b), BUL, bulletText="-"))

    s.append(Paragraph("EDUCATION", HEAD)); s.append(rule())
    s.append(Paragraph(esc(EDUCATION[0]), ROLE))
    s.append(Paragraph("%s | %s" % (esc(EDUCATION[1]), esc(EDUCATION[2])), META))

    doc.build(s)


def build_cover(job, path):
    doc = SimpleDocTemplate(path, pagesize=LETTER,
                            leftMargin=0.85 * inch, rightMargin=0.85 * inch,
                            topMargin=0.7 * inch, bottomMargin=0.7 * inch,
                            title="Sagar Jha - Cover Letter", author="Sagar Jha",
                            subject="%s - %s" % (job["role"], job["company"]))
    s = []
    header(s)
    s.append(Spacer(1, 14))
    s.append(Paragraph("%s - %s" % (esc(job["role"]), esc(job["company"])), ROLE))
    s.append(Spacer(1, 8))
    for para in job["cover"].split("\n\n"):
        s.append(Paragraph(esc(para).replace("\n", "<br/>"), LETTER_BODY))
    doc.build(s)


def slug(t):
    return re.sub(r"_+", "_", re.sub(r"[^A-Za-z0-9]+", "_", t)).strip("_")


manifest = []
for job in JOBS:
    d = os.path.join(OUT, slug(job["company"] + " " + job["role"]))
    os.makedirs(d, exist_ok=True)
    base = "Sagar_Jha_%s_%s" % (slug(job["company"]), slug(job["role"]))
    r = os.path.join(d, base + "_Resume.pdf")
    c = os.path.join(d, base + "_Cover_Letter.pdf")
    build_resume(job, r)
    build_cover(job, c)
    words = len(re.findall(r"[A-Za-z0-9'\-]+", job["cover"]))
    manifest.append((job["company"], job["role"], r, c, words))

for m in manifest:
    print("%-14s %-32s cover_words=%d" % (m[0], m[1], m[4]))
    print("   ", os.path.relpath(m[2], OUT))
    print("   ", os.path.relpath(m[3], OUT))
