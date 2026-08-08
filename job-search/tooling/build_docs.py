"""ATS-friendly resume + cover letter PDF builder (single column, standard headings, no tables/graphics)."""
from fpdf import FPDF

NAME = "SAGAR JHA"
CONTACT = "Mumbai, India  |  +91 88503 38145  |  sagar.jharavi@gmail.com  |  linkedin.com/in/saagar-jha-b26840163  |  github.com/sagarjha1846"

BODY = 9.4
LEAD = 4.3


class Doc(FPDF):
    def __init__(self):
        super().__init__(format="A4", unit="mm")
        self.core_fonts_encoding = "cp1252"
        self.set_auto_page_break(auto=True, margin=12)
        self.set_margins(14, 12, 14)
        self.add_page()

    def name_block(self, tagline=None):
        self.set_font("Helvetica", "B", 17)
        self.cell(0, 7.5, NAME, new_x="LMARGIN", new_y="NEXT", align="C")
        if tagline:
            self.set_font("Helvetica", "", 9.6)
            self.cell(0, 4.6, tagline, new_x="LMARGIN", new_y="NEXT", align="C")
        self.set_font("Helvetica", "", 8.2)
        self.cell(0, 4.4, CONTACT, new_x="LMARGIN", new_y="NEXT", align="C")
        self.ln(1.4)

    def heading(self, text):
        self.ln(1.2)
        self.set_font("Helvetica", "B", 10.4)
        self.cell(0, 5.0, text.upper(), new_x="LMARGIN", new_y="NEXT")
        y = self.get_y()
        self.line(self.l_margin, y, self.w - self.r_margin, y)
        self.ln(1.3)

    def para(self, text, size=BODY):
        self.set_font("Helvetica", "", size)
        self.multi_cell(0, LEAD, text, new_x="LMARGIN", new_y="NEXT", align="L")

    def skill(self, label, text):
        self.set_font("Helvetica", "B", BODY)
        w = self.get_string_width(label + ": ") + 0.6
        self.cell(w, LEAD, label + ":", new_x="RIGHT", new_y="TOP")
        self.set_font("Helvetica", "", BODY)
        self.multi_cell(0, LEAD, text, new_x="LMARGIN", new_y="NEXT", align="L")
        self.ln(0.5)

    def role(self, title, company, dates, location):
        self.set_font("Helvetica", "B", BODY + 0.4)
        dw = self.get_string_width(dates) + 1
        self.cell(self.w - self.l_margin - self.r_margin - dw, LEAD + 0.5,
                  f"{title}, {company}", new_x="RIGHT", new_y="TOP")
        self.set_font("Helvetica", "", BODY - 0.2)
        self.cell(dw, LEAD + 0.5, dates, new_x="LMARGIN", new_y="NEXT", align="R")
        self.set_font("Helvetica", "I", BODY - 0.4)
        self.cell(0, LEAD, location, new_x="LMARGIN", new_y="NEXT")
        self.ln(0.4)

    def bullet(self, text):
        self.set_font("Helvetica", "", BODY)
        x = self.get_x()
        self.cell(3.6, LEAD, "•", new_x="RIGHT", new_y="TOP")
        self.set_x(x + 3.6)
        self.multi_cell(self.w - self.r_margin - (x + 3.6), LEAD, text,
                        new_x="LMARGIN", new_y="NEXT", align="L")
        self.ln(0.35)


def build_resume(path, tagline, summary, skills, experience, projects, education):
    d = Doc()
    d.name_block(tagline)
    d.heading("Professional Summary")
    d.para(summary)
    d.heading("Technical Skills")
    for label, text in skills:
        d.skill(label, text)
    d.heading("Professional Experience")
    for job in experience:
        d.role(job["title"], job["company"], job["dates"], job["location"])
        for b in job["bullets"]:
            d.bullet(b)
        d.ln(0.9)
    if projects:
        d.heading("Projects")
        for p in projects:
            d.set_font("Helvetica", "B", BODY)
            d.cell(0, LEAD, p["name"] + " | " + p["tech"], new_x="LMARGIN", new_y="NEXT")
            for b in p["bullets"]:
                d.bullet(b)
            d.ln(0.7)
    d.heading("Education")
    d.para(education)
    d.output(path)
    return path


def build_cover(path, date_line, recipient, subject, paragraphs):
    d = Doc()
    d.set_font("Helvetica", "B", 14)
    d.cell(0, 6.5, NAME, new_x="LMARGIN", new_y="NEXT")
    d.set_font("Helvetica", "", 8.6)
    d.cell(0, 4.4, CONTACT, new_x="LMARGIN", new_y="NEXT")
    d.ln(3.5)
    d.set_font("Helvetica", "", 10)
    d.cell(0, 5, date_line, new_x="LMARGIN", new_y="NEXT")
    d.ln(2.5)
    d.multi_cell(0, 5, recipient, new_x="LMARGIN", new_y="NEXT")
    d.ln(2.5)
    d.set_font("Helvetica", "B", 10)
    d.multi_cell(0, 5, subject, new_x="LMARGIN", new_y="NEXT")
    d.ln(2.5)
    d.set_font("Helvetica", "", 10)
    for p in paragraphs:
        d.multi_cell(0, 5, p, new_x="LMARGIN", new_y="NEXT")
        d.ln(2.6)
    d.ln(1)
    d.multi_cell(0, 5, "Sincerely,\nSagar Jha", new_x="LMARGIN", new_y="NEXT")
    d.output(path)
    return path
