# -*- coding: utf-8 -*-
"""
Scrape CEMC Gauss (multi-year): questions (from PDFs) + answers & explanations (from Solutions HTML)
Outputs per year: gauss_<YEAR>_grade7.json, gauss_<YEAR>_grade8.json
"""

import re
import io
import json
import sys
import requests
from bs4 import BeautifulSoup
import pdfplumber
from typing import Dict, List, Tuple

BASE_URL = "https://cemc.uwaterloo.ca/sites/default/files/documents"

def build_urls(year: int) -> Tuple[str, str, str]:
    """
    Return (solutions_html, pdf_g7, pdf_g8) URLs for a given year.
    """
    y = str(year)
    solutions_html = f"{BASE_URL}/{y}/{y}GaussSolution.html"
    pdf_g7 = f"{BASE_URL}/{y}/{y}Gauss7Contest.pdf"
    pdf_g8 = f"{BASE_URL}/{y}/{y}Gauss8Contest.pdf"
    return solutions_html, pdf_g7, pdf_g8

# -----------------------------
# Helpers
# -----------------------------
def normalize_space(s: str) -> str:
    # collapse multiple spaces/newlines while preserving basic punctuation spacing
    s = s.replace("\xa0", " ")
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\s*\n\s*", "\n", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip()

def join_lines(lines: List[str]) -> str:
    # join keeping paragraph boundaries
    txt = "\n".join([l.strip() for l in lines if l is not None])
    return normalize_space(txt)

# -----------------------------
# Parse Solutions HTML (answers + explanations)
# -----------------------------
def fetch_solutions(year: int) -> Dict[str, Dict[int, Dict[str, str]]]:
    """
    Parse solutions HTML by DOM headings instead of plain-text markers.
    Return structure:
      {
        "Grade 7": {1: {"answer": "C", "explanation": "..."}, ..., 25: {...}},
        "Grade 8": {1: {...}, ..., 25: {...}}
      }
    """
    solutions_url, _, _ = build_urls(year)
    html = requests.get(solutions_url, timeout=30).text
    soup = BeautifulSoup(html, "lxml")

    result: Dict[str, Dict[int, Dict[str, str]]] = {"Grade 7": {}, "Grade 8": {}}

    # Find grade sections by <h2> heading text
    headings = [h for h in soup.find_all(["h1", "h2", "h3"]) if h.get_text(strip=True)]
    grade_to_block_text: Dict[str, str] = {}

    for i, h in enumerate(headings):
        title_text = h.get_text(" ", strip=True)
        normalized_title = title_text.strip().lower()
        if normalized_title in ("grade 7", "grade 8"):
            title_key = title_text.title()  # "Grade 7" or "Grade 8"
            # Collect all sibling nodes until the next heading of similar level
            content_nodes = []
            # Gather elements until next heading tag in the DOM
            for sib in h.next_siblings:
                if getattr(sib, "name", None) in ("h1", "h2", "h3"):
                    break
                content_nodes.append(sib)
            # Convert collected nodes to text
            block_text = "\n".join(
                (sib.get_text("\n", strip=False) if hasattr(sib, "get_text") else str(sib))
                for sib in content_nodes
            )
            block_text = normalize_space(BeautifulSoup(block_text, "lxml").get_text("\n"))
            grade_to_block_text[title_key] = block_text

    # Fallback: if headings were not discovered, use whole page segmented by literal grade labels
    if not grade_to_block_text:
        full_text = normalize_space(soup.get_text("\n"))
        for title in ("Grade 7", "Grade 8"):
            m = re.search(rf"(?im)\n\s*{re.escape(title)}\s*\n", full_text)
            if not m:
                continue
            start = m.end()
            m_next = re.search(
                rf"(?im)\n\s*{re.escape('Grade 8' if title == 'Grade 7' else 'Grade 7')}\s*\n",
                full_text[start:],
            )
            end = start + (m_next.start() if m_next else len(full_text) - start)
            grade_to_block_text[title] = full_text[start:end]

    # For each grade block, split by question numbers and extract answers
    for title, block in grade_to_block_text.items():
        # Extract all answers in order of appearance. The page shows each explanation followed by
        # an "Answer" marker that may be formatted across lines like "Answer\n: (C)".
        ans_regex = re.compile(r"(?im)Answer\s*:?\s*\(([A-E])\)")
        matches = list(ans_regex.finditer(block))
        if not matches:
            continue
        prev_end = 0
        for idx, m in enumerate(matches, start=1):
            start = m.start()
            end = m.end()
            explanation = block[prev_end:start]
            explanation = normalize_space(explanation)
            answer = m.group(1).upper()
            if 1 <= idx <= 25:
                result[title][idx] = {"answer": answer, "explanation": explanation}
            prev_end = end

    return result

# -----------------------------
# Parse Contest PDFs (questions + choices)
# -----------------------------
def fetch_pdf(url: str) -> bytes:
    r = requests.get(url, timeout=60)
    r.raise_for_status()
    return r.content

def extract_questions_from_pdf(pdf_bytes: bytes, expect_grade: str) -> Dict[int, Dict]:
    """
    Parse questions 1-25 and their choices A–E from the CEMC Gauss PDFs.
    Returns: {1: {"question": "...", "choices": {"A": "...", ...}}, ...}
    Heuristics to handle line wraps and page breaks.
    """
    data: Dict[int, Dict] = {}
    with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
        pages_text = []
        for p in pdf.pages:
            t = p.extract_text() or ""
            pages_text.append(t)

    full = "\n".join(pages_text)
    full = normalize_space(full)

    # Use the full text. The PDFs are per-grade; references to the other grade in the header
    # can cause premature truncation if we attempt to slice by grade labels.
    chunk = full

    # Now in chunk, questions usually appear as:
    # "1. <text possibly spanning lines>\n(A) ... (B) ... (C) ... (D) ... (E) ..."
    # Sometimes options wrap lines. We'll split questions first, then extract options.
    # First split by question headers:
    q_splits = list(re.finditer(r"(?m)^\s*(\d{1,2})\.\s", chunk))
    q_splits.append(re.Match)  # placeholder for typing

    data = {}
    for i in range(len(q_splits) - 1):
        cur = q_splits[i]
        qnum = int(cur.group(1))
        start = cur.end()
        end = q_splits[i + 1].start() if (i + 1) < len(q_splits) - 1 else len(chunk)
        q_block = chunk[start:end].strip()

        # Extract choices. Strategy:
        # Find positions of (A) ... (E). Each may span multiple lines, until next label.
        opt_iter = list(re.finditer(r"\(([A-E])\)\s*", q_block))
        choices = {}
        if opt_iter:
            # Append sentinel at end
            spans = []
            for j in range(len(opt_iter)):
                label = opt_iter[j].group(1)
                s = opt_iter[j].end()
                e = opt_iter[j + 1].start() if j + 1 < len(opt_iter) else len(q_block)
                val = q_block[s:e].strip()
                # Remove line breaks compactly
                val = normalize_space(val)
                choices[label] = val

            # Remove the choices part to leave only question text:
            first_choice_pos = opt_iter[0].start()
            q_text = q_block[:first_choice_pos].strip()
        else:
            # If options were not found due to PDF layout, keep whole as q_text
            q_text = q_block

        q_text = normalize_space(q_text)

        if 1 <= qnum <= 25:
            data[qnum] = {
                "question": q_text,
                "choices": choices if choices else None
            }

    return data

# -----------------------------
# Merge Q (PDF) with A & Expl (HTML)
# -----------------------------
def merge_all(year: int,
              grade: str,
              qmap: Dict[int, Dict],
              amap: Dict[int, Dict[str, str]]) -> Dict:
    problems = []
    for n in range(1, 26):
        q = qmap.get(n, {})
        a = amap.get(n, {})
        problems.append({
            "number": n,
            "question": q.get("question"),
            "choices": q.get("choices"),
            "answer": a.get("answer"),
            "explanation": a.get("explanation")
        })
    return {
        "year": year,
        "grade": int(grade.split()[-1]),
        "problems": problems
    }

# -----------------------------
# Main
# -----------------------------
def scrape_year(year: int) -> Tuple[Dict, Dict]:
    print(f"Year {year}: Fetching solutions (answers + explanations)...")
    sols = fetch_solutions(year)  # {"Grade 7": {..}, "Grade 8": {..}}

    print(f"Year {year}: Fetching PDFs (questions + choices)...")
    solutions_url, pdf_g7_url, pdf_g8_url = build_urls(year)
    g7_pdf = fetch_pdf(pdf_g7_url)
    g8_pdf = fetch_pdf(pdf_g8_url)

    print(f"Year {year}: Parsing PDFs...")
    g7_q = extract_questions_from_pdf(g7_pdf, "Grade 7")
    g8_q = extract_questions_from_pdf(g8_pdf, "Grade 8")

    print(f"Year {year}: Merging...")
    g7 = merge_all(year, "Grade 7", g7_q, sols.get("Grade 7", {}))
    g8 = merge_all(year, "Grade 8", g8_q, sols.get("Grade 8", {}))
    return g7, g8

def parse_year_args(argv: List[str]) -> Tuple[int, int]:
    """
    Return (start_year, end_year) inclusive. Supported forms:
      - no args: defaults to 2025
      - one arg: that specific year
      - two args: start end inclusive (order-independent)
    """
    if len(argv) == 0:
        return 2025, 2025
    if len(argv) == 1:
        y = int(argv[0])
        return y, y
    a, b = int(argv[0]), int(argv[1])
    return (a, b) if a <= b else (b, a)

def main():
    # CLI: python convert.py [YEAR] or python convert.py START_YEAR END_YEAR
    start_year, end_year = parse_year_args(sys.argv[1:])
    wrote_files = []
    for y in range(start_year, end_year + 1):
        try:
            g7, g8 = scrape_year(y)
        except Exception as e:
            print(f"Year {y}: ERROR - {e}")
            continue
        # Write outputs
        g7_path = f"gauss_{y}_grade7.json"
        g8_path = f"gauss_{y}_grade8.json"
        with open(g7_path, "w", encoding="utf-8") as f:
            json.dump(g7, f, ensure_ascii=False, indent=2)
        with open(g8_path, "w", encoding="utf-8") as f:
            json.dump(g8, f, ensure_ascii=False, indent=2)
        wrote_files.extend([g7_path, g8_path])
        print(f"Year {y}: Done. Files written: {g7_path}, {g8_path}")
    if wrote_files:
        print("All done.")
    else:
        print("No files were written.")

if __name__ == "__main__":
    main()
