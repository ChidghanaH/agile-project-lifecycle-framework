#!/usr/bin/env python3
"""Velocity report and simple delivery forecast from a CSV of Sprint results.

Input CSV columns: sprint,committed,completed   (points, whole or decimal)

Usage:
    python automation/velocity_report.py examples/sample-sprints.csv
    python automation/velocity_report.py sprints.csv --window 3 --backlog 120

Uses only the Python standard library. The forecast is a rough planning aid
based on recent history, not a guarantee: small samples give wide uncertainty.
"""
from __future__ import annotations

import argparse
import csv
import math
import statistics
import sys
from dataclasses import dataclass


@dataclass
class Sprint:
    name: str
    committed: float
    completed: float

    @property
    def completion_rate(self) -> float | None:
        return self.completed / self.committed if self.committed else None


def load_sprints(path: str) -> list[Sprint]:
    sprints: list[Sprint] = []
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        missing = {"sprint", "committed", "completed"} - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"missing column(s): {', '.join(sorted(missing))}")
        for line_no, row in enumerate(reader, start=2):
            try:
                committed = float(row["committed"])
                completed = float(row["completed"])
            except (TypeError, ValueError):
                raise ValueError(f"line {line_no}: committed/completed must be numbers") from None
            if committed < 0 or completed < 0:
                raise ValueError(f"line {line_no}: values must not be negative")
            sprints.append(Sprint(row["sprint"].strip(), committed, completed))
    if not sprints:
        raise ValueError("no sprint rows found")
    return sprints


def forecast_sprints(backlog: float, velocity: float) -> int | None:
    """Whole Sprints needed to burn `backlog` points at `velocity` per Sprint."""
    if velocity <= 0:
        return None
    return math.ceil(backlog / velocity)


def build_report(sprints: list[Sprint], window: int, backlog: float | None) -> str:
    recent = sprints[-window:]
    velocities = [s.completed for s in recent]
    mean = statistics.mean(velocities)
    low, high = min(velocities), max(velocities)

    lines = [f"{'Sprint':<12}{'Committed':>10}{'Completed':>10}{'Done %':>8}"]
    for s in sprints:
        rate = s.completion_rate
        pct = f"{rate * 100:5.0f}%" if rate is not None else "   n/a"
        lines.append(f"{s.name:<12}{s.committed:>10g}{s.completed:>10g}{pct:>8}")

    lines += [
        "",
        f"Window: last {len(recent)} Sprint(s)",
        f"Average velocity: {mean:.1f}   (low {low:g}, high {high:g})",
    ]
    if len(velocities) >= 2:
        lines.append(f"Std deviation:    {statistics.stdev(velocities):.1f}")
    else:
        lines.append("Std deviation:    n/a (need 2+ Sprints)")
    if len(velocities) < 3:
        lines.append("WARNING: fewer than 3 Sprints; treat the forecast as very rough.")

    if backlog is not None:
        lines += ["", f"Forecast for a backlog of {backlog:g} points:"]
        for label, vel in (("optimistic (high)", high), ("likely (average)", mean), ("cautious (low)", low)):
            n = forecast_sprints(backlog, vel)
            lines.append(f"  {label:<20} " + (f"{n} Sprint(s)" if n is not None else "cannot forecast (velocity 0)"))
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("csv_path")
    parser.add_argument("--window", type=int, default=3, help="Sprints used for the average (default 3)")
    parser.add_argument("--backlog", type=float, help="remaining backlog in points, for a forecast")
    args = parser.parse_args(argv)
    if args.window < 1:
        parser.error("--window must be at least 1")
    try:
        sprints = load_sprints(args.csv_path)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(build_report(sprints, args.window, args.backlog))
    return 0


if __name__ == "__main__":
    sys.exit(main())
