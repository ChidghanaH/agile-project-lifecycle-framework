# Risk Management

A risk is an uncertain event that, if it happens, affects the project. (An issue is a risk that has already happened.)

## Scoring

Rate **probability** and **impact** from 1 to 5, and multiply.

| Score | Rating | Expected response |
|---|---|---|
| 1–4 | Low | Accept, monitor |
| 5–9 | Medium | Owner plans mitigation |
| 10–16 | High | Mitigation required; report to sponsor |
| 17–25 | Critical | Escalate immediately |

Scale guide: Probability 1 = rare … 5 = almost certain. Impact 1 = negligible … 5 = threatens the project's objectives. Adapt the meaning of impact to your project (time, cost, quality, reputation).

## Response options

**Avoid** (remove the cause) · **Mitigate** (reduce probability or impact) · **Transfer** (e.g. insurance, contract) · **Accept** (knowingly, with a trigger to revisit)

## The register

`risk-register-template.csv` is the blank register. Columns:

`id, description, probability, impact, owner, mitigation, status, review_date`

- `status`: `open` or `closed`
- `review_date`: `YYYY-MM-DD`. Every open risk needs one.

## Automated check

```bash
python automation/risk_register.py risk-management/risk-register-template.csv
python automation/risk_register.py examples/sample-risk-register.csv --strict
```

It calculates the score, sorts by severity and **flags every open risk whose review date has passed**. With `--strict` it exits with an error code if any are overdue, so it can run in CI or a scheduled job. This is a *check you run*, not a system that notifies anyone by itself.

## Escalation procedure (suggested)

1. Critical or High risk → tell the Product Owner / project sponsor within one working day.
2. Overdue review → owner updates the entry or closes it in the next Daily Scrum.
3. Review the top 5 risks in every Sprint Review or steering meeting.
