# Changelog

## 2.0.0

**Rebuilt so the repository matches what it describes.**

### Added
- `scrum/definition-of-done.md` (three profiles + Definition of Ready) and `scrum/retrospective.md` (Start/Stop/Continue, Mad/Sad/Glad, 4Ls).
- `kanban/wip-limits-guide.md`: WIP limits, flow metrics, Little's Law.
- `risk-management/`: scoring guide and blank register.
- `stakeholder-management/`: stakeholder grid, RACI rules, communication plan, escalation path.
- `automation/velocity_report.py` and `automation/risk_register.py` (standard library only) with unit tests.
- Worked examples in `examples/` (clearly marked as fictional).
- GitHub Actions workflow that runs the tests.

### Changed
- Sprint planning template now follows the Scrum Guide 2020 (Why / What / How) and the correct timebox; Definition of Done moved out of the per-Sprint template.
- README rewritten to describe only what exists.

### Removed
- Unsupported claims: percentage improvements, "enterprise-ready" and "used in real PMO environments" statements.
- `pip install -r requirements.txt` / `setup_project.py` instructions (nothing to install; scripts use the standard library).

### Moved
- `templates/scrum-templates/sprint-planning.md` → `scrum/sprint-planning.md`

## 1.0.0

Initial release: sprint planning template and README.
