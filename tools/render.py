"""ATS-friendly PDF renderer for tailored resumes and cover letters.

Single column, standard headings, no tables/graphics/headers/footers.
Text is selectable and extracts cleanly for ATS parsers.
"""

import re

from reportlab.lib.enums import TA_JUSTIFY
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    HRFlowable,
    KeepTogether,
    PageTemplate,
    Paragraph as _Paragraph,
    Spacer,
)

_BARE_AMP = re.compile(r"&(?!(?:amp|lt|gt|quot|apos|#\d+);)")


def Paragraph(text, style, **kwargs):
    """Paragraph that tolerates bare ampersands in resume prose."""
    return _Paragraph(_BARE_AMP.sub("&amp;", text), style, **kwargs)

CONTACT = {
    "name": "SAGAR JHA",
    "location": "Mumbai, India",
    "phone": "+91 88503 38145",
    "email": "sagar.jharavi@gmail.com",
    "linkedin": "linkedin.com/in/saagar-jha-b26840163",
    "github": "github.com/sagarjha1846",
}

NAME = ParagraphStyle(
    "name", fontName="Helvetica-Bold", fontSize=15, leading=18, spaceAfter=2
)
TAGLINE = ParagraphStyle(
    "tagline", fontName="Helvetica", fontSize=9.5, leading=12, spaceAfter=2
)
CONTACT_LINE = ParagraphStyle(
    "contact", fontName="Helvetica", fontSize=8.8, leading=11, spaceAfter=6
)
HEADING = ParagraphStyle(
    "heading", fontName="Helvetica-Bold", fontSize=10, leading=12,
    spaceBefore=8, spaceAfter=2,
)
ROLE = ParagraphStyle(
    "role", fontName="Helvetica-Bold", fontSize=9.6, leading=12, spaceBefore=5,
)
META = ParagraphStyle(
    "meta", fontName="Helvetica-Oblique", fontSize=8.8, leading=11, spaceAfter=2,
)
BULLET = ParagraphStyle(
    "bullet", fontName="Helvetica", fontSize=9, leading=11.6,
    leftIndent=11, bulletIndent=2, spaceAfter=2.2,
)
BODY = ParagraphStyle(
    "body", fontName="Helvetica", fontSize=9.2, leading=12, spaceAfter=5,
    alignment=TA_JUSTIFY,
)
LETTER_BODY = ParagraphStyle(
    "letterbody", fontName="Helvetica", fontSize=10.2, leading=14.5, spaceAfter=9,
)


def _doc(path, top=0.5, bottom=0.5, side=0.6):
    doc = BaseDocTemplate(
        path,
        pagesize=LETTER,
        topMargin=top * inch,
        bottomMargin=bottom * inch,
        leftMargin=side * inch,
        rightMargin=side * inch,
        title="Sagar Jha",
        author="Sagar Jha",
    )
    frame = Frame(
        doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="body",
        leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0,
    )
    doc.addPageTemplates([PageTemplate(id="plain", frames=[frame])])
    return doc


def _rule():
    return HRFlowable(width="100%", thickness=0.6, spaceBefore=1, spaceAfter=3,
                      color="#000000")


def _header(story, tagline):
    story.append(Paragraph(CONTACT["name"], NAME))
    story.append(Paragraph(tagline, TAGLINE))
    story.append(Paragraph(
        " | ".join([CONTACT["location"], CONTACT["phone"], CONTACT["email"],
                    CONTACT["linkedin"], CONTACT["github"]]),
        CONTACT_LINE,
    ))


def _section(story, title):
    story.append(Paragraph(title, HEADING))
    story.append(_rule())


def build_resume(path, resume):
    """resume: dict with tagline, summary, skills[(label, value)], experience[],
    projects[], education[]."""
    story = []
    _header(story, resume["tagline"])

    _section(story, "PROFESSIONAL SUMMARY")
    story.append(Paragraph(resume["summary"], BODY))

    _section(story, "TECHNICAL SKILLS")
    for label, value in resume["skills"]:
        story.append(Paragraph(f"<b>{label}:</b> {value}", BULLET))

    _section(story, "PROFESSIONAL EXPERIENCE")
    for job in resume["experience"]:
        block = [
            Paragraph(f"{job['title']} — {job['employer']}", ROLE),
            Paragraph(f"{job['location']} | {job['dates']}", META),
            Paragraph(job["bullets"][0], BULLET, bulletText="-"),
        ]
        story.append(KeepTogether(block))
        for b in job["bullets"][1:]:
            story.append(Paragraph(b, BULLET, bulletText="-"))

    if resume.get("projects"):
        _section(story, "PROJECTS")
        for proj in resume["projects"]:
            block = [Paragraph(f"{proj['name']} — {proj['stack']}", ROLE)]
            block += [Paragraph(b, BULLET, bulletText="-") for b in proj["bullets"]]
            story.append(KeepTogether(block))

    _section(story, "EDUCATION")
    story.append(Paragraph(resume["education"], BULLET))

    _doc(path).build(story)


def build_cover_letter(path, letter):
    """letter: dict with date, company, role, salutation, paragraphs[]."""
    story = []
    story.append(Paragraph(CONTACT["name"], NAME))
    story.append(Paragraph(
        " | ".join([CONTACT["location"], CONTACT["phone"], CONTACT["email"],
                    CONTACT["linkedin"]]),
        CONTACT_LINE,
    ))
    story.append(_rule())
    story.append(Spacer(1, 8))
    story.append(Paragraph(letter["date"], LETTER_BODY))
    story.append(Paragraph(
        f"<b>{letter['company']}</b><br/>Re: {letter['role']}", LETTER_BODY))
    story.append(Paragraph(letter["salutation"], LETTER_BODY))
    for para in letter["paragraphs"]:
        story.append(Paragraph(para, LETTER_BODY))
    story.append(Paragraph("Sincerely,<br/>Sagar Jha", LETTER_BODY))

    _doc(path, top=0.7, bottom=0.7, side=0.85).build(story)
