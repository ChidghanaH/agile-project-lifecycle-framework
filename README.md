# Agile Project Lifecycle Framework

[![tests](https://github.com/ChidghanaH/agile-project-lifecycle-framework/actions/workflows/tests.yml/badge.svg)](https://github.com/ChidghanaH/agile-project-lifecycle-framework/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A small, practical toolkit of **templates, worked examples and two scripts** for running Scrum and Kanban projects and managing risks and stakeholders. Built as a learning and portfolio project; templates follow the **Scrum Guide 2020**.

## The problem

New teams adopting Agile often lack ready-to-use templates, a shared Definition of Done, a clear view of who decides what, and a simple way to forecast delivery or keep risks from going stale. This repo gives them starting points they can copy and adapt.

## What's inside

| Area | Contents |
|---|---|
| **Scrum** (`scrum/`) | [Sprint planning](scrum/sprint-planning.md) (Why / What / How), [Definition of Done](scrum/definition-of-done.md) (3 profiles + Definition of Ready), [retrospectives](scrum/retrospective.md) (Start/Stop/Continue, Mad/Sad/Glad, 4Ls) |
| **Kanban** (`kanban/`) | [WIP limits and flow metrics guide](kanban/wip-limits-guide.md): lead time, cycle time, throughput, Little's Law, Scrumban |
| **Risk management** (`risk-management/`) | [Scoring guide](risk-management/README.md) (probability × impact, 1–5) and a [blank register](risk-management/risk-register-template.csv) |
| **Stakeholders** (`stakeholder-management/`) | [Power/interest grid, RACI rules, communication plan, escalation path](stakeholder-management/README.md) |
| **Automation** (`automation/`) | `velocity_report.py` (velocity stats + delivery forecast) and `risk_register.py` (scores risks, flags overdue reviews). Standard library only; unit-tested |
| **Examples** (`examples/`) | Filled-in [sprint planning](examples/sprint-planning-example.md), [retrospective](examples/retrospective-example.md), [RACI](examples/raci-example.md), plus sample CSV data |

> The examples use a **fictional** clinic-booking project. All names and numbers are illustrative, not real project data.

## Quick start

Requires Python 3.9+. No packages to install.

```bash
git clone https://github.com/ChidghanaH/agile-project-lifecycle-framework.git
cd agile-project-lifecycle-framework

# Velocity report and forecast for a 100-point backlog
python automation/velocity_report.py examples/sample-sprints.csv --backlog 100

# Score risks and flag overdue reviews (exit code 1 with --strict if any are overdue)
python automation/risk_register.py examples/sample-risk-register.csv --strict

# Run the tests
python -m unittest discover -s automation/tests -v
```

Sample output of the velocity report (last 3 Sprints):

```
Average velocity: 25.7   (low 24, high 27)
Forecast for a backlog of 100 points:
  optimistic (high)    4 Sprint(s)
  likely (average)     4 Sprint(s)
  cautious (low)       5 Sprint(s)
```

## How to use it

- **Scrum team:** start with `scrum/sprint-planning.md`, agree a Definition of Done, then use the retrospective formats.
- **Kanban team:** read `kanban/wip-limits-guide.md` and set limits from your real workflow.
- **Any team:** keep a risk register as a CSV, run the checker before each Sprint Review, and agree a RACI for the main decisions.

## Limitations (honest notes)

- Templates are **starting points**. Adapt them; do not adopt them wholesale.
- The forecast is a rough planning aid from recent history. With fewer than 3 Sprints it is very uncertain.
- The risk script **reports** overdue reviews; it does not send notifications.
- This is a personal project. It has not been measured in a live team, so there are no claimed performance improvements.

## Roadmap

- Kanban cycle-time script (from created/started/done dates)
- Burn-down chart output
- Sprint Review template and example

See [CHANGELOG.md](CHANGELOG.md) for version history.

## Author

**Chidghana Hemantharaju**, MSc Business Analytics, Munich, Germany
[LinkedIn](https://www.linkedin.com/in/chidghana-hemantharaju/)
