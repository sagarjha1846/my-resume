"""Build ATS-friendly resume and cover letter PDFs from plain-text source blocks.

Single column, standard headings, no tables/graphics/icons, embedded base-14 fonts.
Usage: python3 tools/build_docs.py
"""

import os
import re

from reportlab.lib.pagesizes import LETTER
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "output")

MARGIN_X = 46
MARGIN_TOP = 44
MARGIN_BOT = 40
PAGE_W, PAGE_H = LETTER
BODY_W = PAGE_W - 2 * MARGIN_X


def wrap(text, font, size, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = w if not cur else cur + " " + w
        if stringWidth(trial, font, size) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines or [""]


class Doc:
    def __init__(self, path):
        self.c = canvas.Canvas(path, pagesize=LETTER)
        self.y = PAGE_H - MARGIN_TOP

    def space(self, n):
        self.y -= n

    def _page_break(self, need):
        if self.y - need < MARGIN_BOT:
            self.c.showPage()
            self.y = PAGE_H - MARGIN_TOP
            return True
        return False

    def line(self, text, font="Helvetica", size=9.4, leading=11.6, indent=0, color=(0, 0, 0)):
        for ln in wrap(text, font, size, BODY_W - indent):
            self._page_break(leading)
            self.c.setFont(font, size)
            self.c.setFillColorRGB(*color)
            self.c.drawString(MARGIN_X + indent, self.y, ln)
            self.y -= leading

    def name(self, text):
        self.c.setFont("Helvetica-Bold", 19)
        self.c.setFillColorRGB(0, 0, 0)
        self.c.drawString(MARGIN_X, self.y, text)
        self.y -= 20

    def heading(self, text):
        self._page_break(30)
        self.y -= 7
        self.c.setFont("Helvetica-Bold", 10.6)
        self.c.setFillColorRGB(0, 0, 0)
        self.c.drawString(MARGIN_X, self.y, text.upper())
        self.y -= 4.5
        self.c.setLineWidth(0.7)
        self.c.line(MARGIN_X, self.y, PAGE_W - MARGIN_X, self.y)
        self.y -= 11

    def role(self, title, org, meta):
        self._page_break(26)
        self.c.setFont("Helvetica-Bold", 10.2)
        self.c.setFillColorRGB(0, 0, 0)
        self.c.drawString(MARGIN_X, self.y, title)
        self.c.setFont("Helvetica", 9.2)
        w = stringWidth(meta, "Helvetica", 9.2)
        self.c.drawString(PAGE_W - MARGIN_X - w, self.y, meta)
        self.y -= 11.5
        self.c.setFont("Helvetica-Oblique", 9.4)
        self.c.drawString(MARGIN_X, self.y, org)
        self.y -= 12

    def bullet(self, text):
        lines = wrap(text, "Helvetica", 9.4, BODY_W - 12)
        for i, ln in enumerate(lines):
            self._page_break(11.6)
            self.c.setFont("Helvetica", 9.4)
            self.c.setFillColorRGB(0, 0, 0)
            if i == 0:
                self.c.drawString(MARGIN_X, self.y, "-")
            self.c.drawString(MARGIN_X + 12, self.y, ln)
            self.y -= 11.6

    def skill(self, label, value):
        text = label + ": " + value
        lines = wrap(text, "Helvetica", 9.4, BODY_W)
        for i, ln in enumerate(lines):
            self._page_break(11.6)
            self.c.setFillColorRGB(0, 0, 0)
            if i == 0:
                self.c.setFont("Helvetica-Bold", 9.4)
                lw = stringWidth(label + ":", "Helvetica-Bold", 9.4)
                self.c.drawString(MARGIN_X, self.y, label + ":")
                self.c.setFont("Helvetica", 9.4)
                self.c.drawString(MARGIN_X + lw + 3, self.y, ln[len(label) + 2:])
            else:
                self.c.setFont("Helvetica", 9.4)
                self.c.drawString(MARGIN_X, self.y, ln)
            self.y -= 11.6

    def save(self, title):
        self.c.setTitle(title)
        self.c.setAuthor("Sagar Jha")
        self.c.save()


CONTACT = "Mumbai, India | +91 88503 38145 | sagar.jharavi@gmail.com | linkedin.com/in/saagar-jha-b26840163 | github.com/sagarjha1846"


def build_resume(spec, filename):
    d = Doc(os.path.join(OUT, filename))
    d.name("SAGAR JHA")
    d.line(spec["tagline"], "Helvetica-Bold", 10, 12.5)
    d.line(CONTACT, "Helvetica", 8.8, 11)
    d.space(2)

    d.heading("Professional Summary")
    d.line(spec["summary"])

    d.heading("Technical Skills")
    for label, value in spec["skills"]:
        d.skill(label, value)

    d.heading("Professional Experience")
    for job in spec["experience"]:
        d.role(job["title"], job["org"], job["meta"])
        for b in job["bullets"]:
            d.bullet(b)
        d.space(2)

    d.heading("Projects")
    for p in spec["projects"]:
        d.line(p["name"], "Helvetica-Bold", 9.6, 11.6)
        for b in p["bullets"]:
            d.bullet(b)

    d.heading("Education")
    d.line("Bachelor of Engineering, Electronics - Vivekanand Education Society's Institute of "
           "Technology (VESIT), University of Mumbai, 2019")
    d.save(spec["tagline"])
    return filename


def build_cover_letter(spec, filename):
    d = Doc(os.path.join(OUT, filename))
    d.name("SAGAR JHA")
    d.line(CONTACT, "Helvetica", 8.8, 11)
    d.space(10)
    d.line(spec["date"], "Helvetica", 9.6, 13)
    d.space(4)
    for ln in spec["addressee"]:
        d.line(ln, "Helvetica", 9.6, 12.5)
    d.space(8)
    d.line(spec["subject"], "Helvetica-Bold", 10, 14)
    d.space(4)
    for para in spec["body"]:
        d.line(para, "Helvetica", 9.8, 13.2)
        d.space(7)
    d.space(4)
    d.line("Sincerely,", "Helvetica", 9.8, 13)
    d.line("Sagar Jha", "Helvetica", 9.8, 13)
    d.save(spec["subject"])
    return filename


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    import specs

    for spec in specs.RESUMES:
        print("resume ->", build_resume(spec, spec["filename"]))
    for spec in specs.LETTERS:
        print("letter ->", build_cover_letter(spec, spec["filename"]))
