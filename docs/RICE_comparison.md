# RICE Comparison (Settle Smart / Splitwise PMF Project)

## Context
- **Product:** Splitwise (India)
- **North-star metric:** Increase % of shared expenses fully settled within 7 days of being added.
- **MVP focus (chosen):** Settle Smart (clarity + trust + self-serve record/confirm)
- **Constraints:** No nudges/reminders to people who owe, no incentives/gamification, no payment/UPI flow changes, no money movement, no payment credentials, no contacting others on the user’s behalf.

## Scoring assumptions (estimated)
These scores are **relative project estimates** (not real product analytics).

- **Reach** = % of target users affected per month (estimate)
- **Impact** = 0.25 (minimal) to 3 (massive) impact on 7-day settlement/recording
- **Confidence** = % confidence in estimates
- **Effort** = person-weeks (lower is better)
- **RICE formula** = `(Reach × Impact × Confidence) / Effort`

## RICE table

| Option | Reach | Impact | Confidence | Effort | RICE | Constraint status | Notes |
|---|---:|---:|---:|---:|---:|---|---|
| **A. Settle Smart (clarity + trust + self-serve record/confirm) [Chosen]** | 70 | 2.0 | 70% | 3 | **32.7** | Allowed | Directly targets observed gaps (confusion/trust/recording drift) and supports user-side closure. |
| **B. Better split explanation UI only (no AI, no recording flow)** | 60 | 1.2 | 75% | 2 | **27.0** | Allowed | Improves understanding, but misses “paid outside but forgot to record” cases. |
| **C. Reminder nudges to people who owe** | 80 | 2.0 | 65% | 2 | **52.0** | Not allowed | High potential, but violates “no reminders/nudges to people who owe money”. |
| **D. Payment/UPI flow changes or in-app settlement automation** | 90 | 2.5 | 50% | 8 | **14.1** | Not allowed | High effort/risk and violates “no payment/UPI flow changes” / “MVP must not move money”. |

## Why Option A was selected
- **Highest viable RICE among allowed options** (A > B > D; C is disallowed by constraints).
- **Best evidence fit (directional, n=11 survey):**
  - 6/11 paid outside the app but forgot to update (recording drift)
  - 5/11 reported confusion/disagreement at least sometimes/frequently
  - 4/11 settled in 8–15 days (outside 7-day window)
- **Constraint-safe**: improves clarity/trust/recording without nudges, incentives, or payment-flow changes.

## Caveats
- Scores are directional estimates for project prioritization, not production analytics.
- Survey evidence is small-sample (**n=11**) and should be validated with interviews/usability tests.
- Outcome impact should be measured through MVP tests and leading indicators (task success, trust, record/confirm actions, 7-day closure trend).