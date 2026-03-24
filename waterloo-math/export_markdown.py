#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Export Gauss JSON files to Markdown.

Input: gauss_<YEAR>_grade7.json / gauss_<YEAR>_grade8.json (schema produced by convert.py)
Output: gauss_<YEAR>_grade7.md / gauss_<YEAR>_grade8.md
"""

import json
import glob
import os
from typing import Dict, Any, List


def render_markdown(doc: Dict[str, Any]) -> str:
    year = doc.get("year")
    grade = doc.get("grade")
    problems: List[Dict[str, Any]] = doc.get("problems", [])

    lines: List[str] = []
    lines.append(f"# CEMC Gauss {year} — Grade {grade}")
    lines.append("")
    lines.append("This document contains the 25 multiple-choice problems, their answers, and official explanations.")
    lines.append("")

    for problem in problems:
        number = problem.get("number")
        question = (problem.get("question") or "").strip()
        choices = problem.get("choices") or {}
        answer = (problem.get("answer") or "").strip()
        explanation = (problem.get("explanation") or "").strip()

        lines.append(f"## Problem {number}")
        lines.append("")
        if question:
            lines.append(question)
            lines.append("")

        if isinstance(choices, dict) and choices:
            # Ensure consistent option order A-E if present
            option_order = ["A", "B", "C", "D", "E"]
            for opt in option_order:
                if opt in choices and choices[opt] is not None:
                    choice_text = str(choices[opt]).strip()
                    if choice_text:
                        lines.append(f"- {opt}: {choice_text}")
            lines.append("")

        if answer:
            lines.append(f"- Answer: **{answer}**")
            lines.append("")

        if explanation:
            lines.append("**Explanation**:")
            lines.append("")
            lines.append(explanation)
            lines.append("")

        # Visual separator between problems
        lines.append("---")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def convert_file(json_path: str) -> str:
    with open(json_path, "r", encoding="utf-8") as f:
        doc = json.load(f)
    md = render_markdown(doc)
    md_path = os.path.splitext(json_path)[0] + ".md"
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md)
    return md_path


def main():
    # Find all Gauss JSON exports in current directory
    json_files = sorted(glob.glob("gauss_*_grade7.json") + glob.glob("gauss_*_grade8.json"))
    if not json_files:
        print("No gauss_*.json files found in current directory.")
        return
    out_files: List[str] = []
    for path in json_files:
        try:
            out = convert_file(path)
            out_files.append(out)
            print(f"Wrote {out}")
        except Exception as exc:
            print(f"Failed to convert {path}: {exc}")
    if out_files:
        print("All done.")


if __name__ == "__main__":
    main()


