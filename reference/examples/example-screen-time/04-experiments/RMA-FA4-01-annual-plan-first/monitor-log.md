# Monitor log: RMA-FA4-01

Sample data (see `../../README.md`).

| Date | Split (control / b) | Event volumes | Guardrails | Outside events (contamination) | Action |
|---|---|---|---|---|---|
| 2027-02-16 | 50.0 / 50.0 | paywall_open 1,400 a day; trial_start with `plan` in both arms | not read yet | none | none |
| 2027-03-01 | 50.1 / 49.9 | steady | trial to paid not readable yet | none | none |
| 2027-03-22 | 50.0 / 50.0 | steady | inside stop lines | none | read as planned |

Alerts set on: split past 49/51, `trial_start` volume down 30% day on day; told: Sam.
