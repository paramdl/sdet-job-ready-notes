"""Combine parts/*.md into one book, sanity-check tables, render the PDF.

Run: pip install -r requirements.txt && python build.py
"""
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
parts = sorted((HERE / "parts").glob("*.md"))
book = "# SDET Job-Ready Notes\n\n" + "\n\n".join(p.read_text(encoding="utf-8").strip() for p in parts) + "\n"
(HERE / "SDET-JobReady-Notes.md").write_text(book, encoding="utf-8")

# Tables are split naively on "|", so a pipe inside a cell breaks the row. Catch it before rendering.
problems, in_code = [], False
lines = book.split("\n")
i = 0
while i < len(lines):
    s = lines[i].strip()
    if s.startswith("```"):
        in_code = not in_code
    if not in_code and s.startswith("|") and s.endswith("|"):
        header_cols = len(s.strip("|").split("|"))
        j = i
        while j < len(lines) and lines[j].strip().startswith("|") and lines[j].strip().endswith("|"):
            cols = len(lines[j].strip().strip("|").split("|"))
            if cols != header_cols:
                problems.append(f"line {j + 1}: {cols} cells, header has {header_cols}: {lines[j].strip()[:90]}")
            j += 1
        i = j
        continue
    i += 1

if problems:
    print("TABLE PROBLEMS:\n" + "\n".join(problems))
    sys.exit(1)

cmd = [sys.executable, str(HERE / "md2pdf.py"), str(HERE / "SDET-JobReady-Notes.md"),
       str(HERE / "SDET-JobReady-Notes.pdf"), "SDET Job-Ready Notes",
       "From AI-assisted to job-ready: roadmap, notes, sample programs and interview preparation",
       "16-week plan · TypeScript · Playwright · API · Java/Selenium · DSA · AI testing · Interview & HR Q&A",
       "Print, practise, tick the boxes. AI is your tutor, not your typist."]
subprocess.run(cmd, check=True)
print(f"built from {len(parts)} parts")
