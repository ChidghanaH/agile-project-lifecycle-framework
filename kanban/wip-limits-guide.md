# Kanban: WIP Limits and Flow Metrics

Kanban's core idea: **limit work in progress (WIP) so work finishes instead of piling up.**

## Board setup

1. **Map your real workflow**, one column per step work actually goes through (e.g. Backlog → Analysis → In Progress → Review → Done). Do not copy someone else's columns.
2. **Set a WIP limit per column** (or per person/swimlane).
3. **Define a pull policy:** nobody starts new work while the column to their right has no free slot.
4. **Write the policies on the board** (what "Done" means in each column, how to treat urgent items).

## Choosing a starting WIP limit

There is no universal number. Start with a rule of thumb, then adjust from evidence:

- Start at **roughly the number of people working in that column**, or slightly below.
- If work is waiting a long time in a column, the limit is probably too high.
- If people are idle because the limit blocks them, the limit is too low, *or* the real problem is a bottleneck downstream. Fix the bottleneck first.

Change the limit one step at a time and review after 2–4 weeks.

## Flow metrics (what to measure)

| Metric | Definition | How to read it |
|---|---|---|
| **Lead time** | Time from request created to delivered | What the customer experiences |
| **Cycle time** | Time from work started to delivered | What the team controls |
| **Throughput** | Items finished per period (e.g. per week) | Capacity trend |
| **WIP** | Items currently in progress | Should stay at or below limits |
| **Blocked time** | Time items spend blocked | Shows where to improve |

Little's Law links them: **average cycle time ≈ average WIP ÷ average throughput.** If cycle time is too long, reduce WIP.

## Reporting without spreadsheets of doom

Track, for each finished item, just three dates: **created, started, done**. From that you can compute lead time, cycle time and throughput. Use percentiles (e.g. "85% of items finish within N days") rather than averages when you forecast.

## Common mistakes

- Setting limits but ignoring them when busy. A limit that is never enforced is decoration.
- Treating every item as equal size without checking. Slice work to a similar scale.
- Measuring individuals instead of the system.
- Adding columns for every handoff, which hides delays.

## Scrumban (hybrid)

Keep Scrum's cadence (Sprint Goal, Review, Retro) but use Kanban's WIP limits and pull system inside the Sprint. Reasonable for support-heavy or unpredictable-work teams.
