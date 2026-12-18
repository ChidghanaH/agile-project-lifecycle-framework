# Worked Example: RACI Matrix

> **Illustrative example on a fictional project** (online appointment booking for a clinic). Roles and assignments are made up to show the method.

Legend: **R** responsible · **A** accountable (exactly one per row) · **C** consulted · **I** informed

| Deliverable / decision | Product Owner | Scrum Master | Developers | Business Analyst | Clinic manager (sponsor) |
|---|---|---|---|---|---|
| Product vision and priorities | **A/R** | I | C | C | C |
| Requirements and acceptance criteria | A | I | C | **R** | C |
| Sprint Goal | **A** | C | R | I | I |
| Technical design | I | I | **A/R** | C | I |
| Working software increment | I | I | **A/R** | C | I |
| Release to patients | **A** | R | R | I | **C** |
| Budget changes | C | I | I | I | **A/R** |

## Checks applied

- [x] Every row has exactly one **A** (rows with "A/R" mean the same person is accountable and does the work).
- [x] Every row has at least one **R**.
- [x] The Business Analyst is not accountable for everything just because they write the documents.
- [x] Consulted (C) is used sparingly.

## Common mistakes this avoids

- **Two As on one row:** nobody can make the final call.
- **No R:** everyone assumes someone else does it.
- **Everyone is C:** decisions take forever.
