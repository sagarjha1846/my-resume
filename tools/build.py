"""Build tailored resume and cover letter PDFs for each accepted job."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from render import build_cover_letter, build_resume  # noqa: E402
from jobs import colgate, idfy, incommon, mfa_technologies, tcs  # noqa: E402

DATE = "2026-08-13"
LETTER_DATE = "13 August 2026"
OUT_ROOT = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "applications",
    DATE,
)

MODULES = [idfy, colgate, tcs, incommon, mfa_technologies]


def main():
    for mod in MODULES:
        folder = os.path.join(OUT_ROOT, mod.SLUG)
        os.makedirs(folder, exist_ok=True)

        resume_path = os.path.join(folder, f"Sagar_Jha_Resume_{mod.SLUG}.pdf")
        letter_path = os.path.join(folder, f"Sagar_Jha_Cover_Letter_{mod.SLUG}.pdf")

        build_resume(resume_path, mod.RESUME)
        letter = dict(mod.LETTER, date=LETTER_DATE)
        build_cover_letter(letter_path, letter)

        print(f"{os.path.relpath(resume_path, OUT_ROOT)}")
        print(f"{os.path.relpath(letter_path, OUT_ROOT)}")


if __name__ == "__main__":
    main()
