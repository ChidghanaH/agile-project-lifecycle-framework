# Worked Example: Sprint Planning

> **Illustrative example on a fictional project** ("online appointment booking for a small clinic"). All names and numbers are made up to show how to fill in the template. They are not real data.

## Meeting information

| Field | Value |
|---|---|
| Sprint number | 6 |
| Dates | 2 Mar – 13 Mar |
| Sprint length | 2 weeks |
| Facilitator | Sam (Scrum Master) |
| Product Owner | Dana |
| Developers present | Lee, Ravi, Mia, Tom |

## Topic 1: Why?

**Sprint Goal:**

> Patients can book, change and cancel an appointment online without calling the clinic.

**Why it matters:** reception currently spends a large share of the day on phone bookings. Self-service is the main outcome the clinic wants from this release.

*Check:* at Sprint Review we can show a patient booking and cancelling. Anyone can tell whether the goal is met.

## Topic 2: What?

### Capacity

| Member | Working days | Focus factor | Available hours |
|---|---|---|---|
| Lee | 10 | 0.7 | 56 |
| Ravi | 9 (1 day leave) | 0.7 | 50 |
| Mia | 10 | 0.6 (supports another team) | 48 |
| Tom | 10 | 0.7 | 56 |

(Hours = days × 8 × focus factor.) Total ≈ 210 hours.

### Velocity

Running `python automation/velocity_report.py examples/sample-sprints.csv` gives an average of **25.7 points** for the last three Sprints (completed: 26, 24, 27).

### Selected items

| Priority | ID | Item | Points | Dependencies | Ready? |
|---|---|---|---|---|---|
| 1 | B-41 | Patient picks a free slot and books | 8 | Calendar API | Yes |
| 2 | B-42 | Patient cancels a booking | 5 | B-41 | Yes |
| 3 | B-43 | Patient reschedules a booking | 5 | B-41 | Yes |
| 4 | B-44 | Confirmation email on booking | 3 | Email provider account | Yes |
| 5 | B-47 | Reception sees online bookings in the existing list | 3 | B-41 | Yes |

**Forecast total: 24 points** (average velocity 25.7, so slightly under, which is sensible).

**Not selected, with reason:** B-45 "SMS reminders" (needs a provider contract, not yet approved).

## Topic 3: How?

| Item | Task | Owner | Est. (h) |
|---|---|---|---|
| B-41 | Slot availability endpoint | Lee | 8 |
| B-41 | Booking form UI | Mia | 8 |
| B-41 | Prevent double booking (concurrency) | Ravi | 6 |
| B-42 | Cancel endpoint + UI | Tom | 10 |
| … | … | … | … |

## Risks, dependencies, blockers

| Type | Description | Owner | Next step |
|---|---|---|---|
| Dependency | Calendar API access key from the clinic's IT | Dana | Needed by Day 2 |
| Risk | Double booking under load | Ravi | Logged as R7 in the risk register |

## Outputs

- [x] Sprint Goal agreed
- [x] Sprint Backlog visible on the board
- [x] Items checked against the Definition of Done (Profile A)
- [x] New risk logged
- [x] Review set for 13 Mar 14:00, Retrospective 13 Mar 15:30
