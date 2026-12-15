#!/usr/bin/env python3
"""Score a risk register CSV, sort by severity and flag overdue reviews.

Input CSV columns:
    id,description,probability,impact,owner,mitigation,status,review_date
probability and impact are 1-5; status is open/closed; review_date is YYYY-MM-DD.

Usage:
    python automation/risk_register.py risks.csv
    python automation/risk_register.py risks.csv --strict          # exit 1 if any open risk is overdue
    python automation/risk_register.py risks.csv --today 2026-06-01

Uses only the Python standard library. It reports; it does not notify anyone.
"""
from __future__ import annotations

import argparse
import csv
import sys
from dataclasses import dataclass
from datetime import date

REQUIRED = {"id", "description", "probability", "impact", "owner", "mitigation", "status", "review_date"}


def rating(score: int) -> str:
    if score >= 17:
        return "Critical"
    if score >= 10:
        return "High"
    if score >= 5:
        return "Medium"
    return "Low"


@dataclass
class Risk:
    id: str
    description: str
    probability: int
    impact: int
    owner: str
    status: str
    review_date: date | None

    @property
    def score(self) -> int:
        return self.probability * self.impact

    @property
    def is_open(self) -> bool:
        return self.status == "open"

    def overdue(self, today: date) -> bool:
        return self.is_open and (self.review_date is None or self.review_date < today)


def _scale(value: str, field: str, line_no: int) -> int:
    try:
        number = int(value)
    except (TypeError, ValueError):
        raise ValueError(f"line {line_no}: {field} must be a whole number 1-5") from None
    if not 1 <= number <= 5:
        raise ValueError(f"line {line_no}: {field} must be between 1 and 5")
    return number


def load_risks(path: str) -> list[Risk]:
    risks: list[Risk] = []
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        missing = REQUIRED - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"missing column(s): {', '.join(sorted(missing))}")
        for line_no, row in enumerate(reader, start=2):
            # Skip the untouched blank row shipped in the template.
            if not (row["description"] or "").strip() and not (row["probability"] or "").strip():
                continue
            status = (row["status"] or "").strip().lower()
            if status not in {"open", "closed"}:
                raise ValueError(f"line {line_no}: status must be 'open' or 'closed'")
            raw_date = (row["review_date"] or "").strip()
            try:
                review = date.fromisoformat(raw_date) if raw_date else None
            except ValueError:
                raise ValueError(f"line {line_no}: review_date must be YYYY-MM-DD") from None
            risks.append(
                Risk(
                    id=row["id"].strip(),
                    description=row["description"].strip(),
                    probability=_scale(row["probability"], "probability", line_no),
                    impact=_scale(row["impact"], "impact", line_no),
                    owner=row["owner"].strip(),
                    status=status,
                    review_date=review,
                )
            )
    return risks


def build_report(risks: list[Risk], today: date) -> tuple[str, int]:
    """Return (report text, number of overdue open risks)."""
    if not risks:
        return "No risks recorded.", 0
    ordered = sorted(risks, key=lambda r: (not r.is_open, -r.score, r.id))
    lines = [f"{'ID':<5}{'Score':>6} {'Rating':<9}{'Status':<8}{'Owner':<12}{'Review':<12}Description"]
    overdue = 0
    for r in ordered:
        flag = ""
        if r.overdue(today):
            overdue += 1
            flag = "  <-- REVIEW OVERDUE" if r.review_date else "  <-- NO REVIEW DATE"
        review = r.review_date.isoformat() if r.review_date else "-"
        lines.append(
            f"{r.id:<5}{r.score:>6} {rating(r.score):<9}{r.status:<8}{r.owner[:11]:<12}{review:<12}{r.description}{flag}"
        )
    open_risks = [r for r in risks if r.is_open]
    lines += [
        "",
        f"Open: {len(open_risks)}   Critical/High open: "
        f"{sum(1 for r in open_risks if r.score >= 10)}   Overdue reviews: {overdue}",
    ]
    return "\n".join(lines), overdue


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("csv_path")
    parser.add_argument("--today", type=date.fromisoformat, default=None, help="override today's date (YYYY-MM-DD)")
    parser.add_argument("--strict", action="store_true", help="exit 1 if any open risk is overdue")
    args = parser.parse_args(argv)
    try:
        risks = load_risks(args.csv_path)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    report, overdue = build_report(risks, args.today or date.today())
    print(report)
    return 1 if (args.strict and overdue) else 0


if __name__ == "__main__":
    sys.exit(main())
