# Sprint Planning Template

Based on the **Scrum Guide 2020**. Sprint Planning answers three questions: **Why** is this Sprint valuable, **What** can be Done, and **How** will the work get done.

**Timebox:** maximum 8 hours for a one-month Sprint; shorter Sprints usually need less.
Rule of thumb: about 2 hours per week of Sprint (a 2-week Sprint is roughly 4 hours *in total*, not per part).

---

## Meeting information

| Field | Value |
|---|---|
| Sprint number | |
| Dates | Start – End |
| Sprint length | e.g. 2 weeks |
| Facilitator | (usually the Scrum Master) |
| Product Owner | |
| Developers present | |

---

## Topic 1: Why is this Sprint valuable?

The Product Owner proposes how the product could increase its value in this Sprint. The whole team then agrees on a **Sprint Goal**.

**Proposed Sprint Goal** (one sentence, an outcome rather than an activity):

> 

**Why it matters to users or stakeholders:**

> 

Check: can someone outside the team tell, at the end of the Sprint, whether the goal was met? If not, rewrite it.

---

## Topic 2: What can be Done this Sprint?

### Capacity

Capacity is measured in **hours**; velocity is measured in **points**. Do not mix them. Use capacity as a sanity check and velocity to forecast.

| Team member | Working days in Sprint | Focus factor* | Available hours |
|---|---|---|---|
| | | | |

\*Share of a working day spent on Sprint work after meetings, support, etc. (often 0.6–0.8). Use your own measured value.

### Velocity (completed points only, never committed)

| Sprint | Completed points |
|---|---|
| N-3 | |
| N-2 | |
| N-1 | |
| **Average of last 3** | |

Generate this automatically with `automation/velocity_report.py`.

### Selected Product Backlog items

| Priority | Item ID | User story / item | Points | Dependencies | Meets Definition of Ready? |
|---|---|---|---|---|---|
| | | | | | |

**Forecast total points:** ______ (should be close to recent average velocity, not above it)

---

## Topic 3: How will the chosen work get done?

Developers plan the work: break items into tasks of one day or less where possible. The plan needs to be detailed enough to inspect progress at the Daily Scrum.

| Item ID | Task | Owner (self-assigned) | Estimate (h) |
|---|---|---|---|
| | | | |

---

## Risks, dependencies, blockers

| Type | Description | Owner | Needed by / next step |
|---|---|---|---|
| Risk | | | Log it in the risk register (`risk-management/`) |
| Dependency | | | |
| Blocker | | | |

---

## Outputs of the meeting

- [ ] Sprint Goal agreed
- [ ] Sprint Backlog (selected items + plan) visible to everyone
- [ ] Items meet the team's **Definition of Done** (`scrum/definition-of-done.md`). The DoD belongs to the team and is *not* renegotiated per Sprint.
- [ ] New risks logged
- [ ] Dates set for Sprint Review and Retrospective

## Notes and decisions

> 

---

*Template version 2.0. Worked example: `examples/sprint-planning-example.md`.*
