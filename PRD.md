# PRD — Settle Smart (Splitwise, India)

## 1) Overview

**Product:** Splitwise (India context)  
**Feature/MVP name:** Settle Smart  
**Document type:** Product Requirements Document (PRD)  
**North-star metric:** Increase the % of shared expenses fully settled within 7 days of being added.

Settle Smart is a user-initiated, AI-native decision-support experience that helps a user understand a shared expense, check confidence in the split, and choose a clear next step to close their side of the settlement loop (including recording off-app payments). It is designed to reduce reconciliation uncertainty and delayed closure without moving money or contacting others.

## 2) Problem statement

Shared expenses in Splitwise are often added, but not always fully settled/recorded within 7 days. Payment convenience alone does not guarantee closure: users may be unsure what they owe, doubt the split, delay deciding what to do, or pay outside the app without recording it. This creates pending balances, manual follow-up, and lower trust in balances.

## 3) Goals

### Product goals
- Help users quickly understand **how much they owe and why**.
- Increase user confidence before taking action (or clearly flag uncertainty).
- Help users choose a clear next step: **settle now / mark as settled / need to verify**.
- Make it easy to record off-app settlements so app state matches reality.
- Reduce user-side reconciliation effort and confusion.

### Business goal
- Improve the north-star metric: **% of shared expenses fully settled within 7 days of being added**.

## 4) Non-goals (explicit)

- No automated reminders/nudges to people who owe money.
- No monetary incentives, rewards, or gamification.
- No changes to payments/UPI rails or checkout flows.
- No money movement, no payment execution, no wallet/bank integration.
- No collecting/holding UPI IDs, bank details, payment credentials, or payment screenshots.
- No messaging/calling/notifying other people on the user’s behalf.
- No logged-in scraping or app scraping.

## 5) Target users

Primary users (India context, Splitwise/shared-expense users):
- Flatmates/roommates managing recurring shared expenses
- Friends managing trip/group outing expenses
- Office/group meal or cab-sharing users
- Users who sometimes settle outside the app (cash/UPI) and need to record closure

## 6) Jobs To Be Done (JTBD)

When I am reviewing a shared expense, I want to quickly understand what I owe and whether the split looks right, so I can confidently settle it or record it as settled and avoid pending confusion later.

## 7) User journey (MVP)

1. User opens Settle Smart and enters expense details (user-provided input only).
2. System shows a plain-language summary of the expense and amount owed/share.
3. System highlights uncertainty/risk signals (missing info / needs verification) when applicable.
4. System suggests a user-side next step (on-screen): settle now, mark as settled, or need to verify.
5. User records the outcome (including paid outside app) for their own closure tracking.
6. User leaves with a clearer balance status and reduced reconciliation ambiguity.

## 8) Scope

### In scope (MVP)
- Streamlit web prototype (multipage app) with Settle Smart page
- Manual/user-provided expense input form
- AI-generated structured analysis (Gemini) with safe fallback/demo behavior
- Plain-language explanation: amount, split breakdown, confidence/uncertainty, suggested next step
- Off-app settlement recording guidance (user-side record action in prototype)
- AI Evidence Log for transparency (sources, golden set, agreement checks, failures, corrections)
- Localization demo for key labels/outputs (English/Hindi/Hinglish) as a safe demo layer

### Out of scope (MVP)
- Real Splitwise account integration / live account sync
- Actual payment initiation or UPI deep-link execution changes
- Notifications/reminders to other users
- Social/messaging features
- Production-grade identity, ledger, or financial transaction system

## 9) Functional requirements

### FR1 — Expense input (user-provided)
- User can enter expense context (e.g., amount, participants/split context, notes/category/context).
- UI must not request PII or payment-sensitive data.

### FR2 — AI summary & breakdown
- System generates a plain-language summary of the expense.
- System explains amount owed/share and split logic in a readable format.

### FR3 — Uncertainty/confidence signal
- System flags ambiguity or missing details and indicates when verification is needed.
- System must avoid false certainty when input is incomplete.

### FR4 — Next-step recommendation (user-side only)
- System recommends an on-screen next step for the current user:
  - settle now
  - mark as settled
  - need to verify
- Recommendations must not include contacting others or sending reminders.

### FR5 — Off-app recording support
- System supports a user-side path for “paid outside app / mark as settled” style closure recording in the prototype.

### FR6 — AI evidence & reviewability
- AI outputs can be evaluated against a golden set (agreement/mismatch/error).
- Failures and rejected/corrected outputs can be logged for review.

### FR7 — Safe fallback behavior
- If Gemini/API key is unavailable, the app shows demo/fallback behavior where implemented (no crash).

## 10) Non-functional requirements

- **Privacy & safety:** no PII/payment credentials; public evidence only for research/discovery.
- **Transparency:** AI outputs are reviewable; evidence log supports corrections.
- **Usability:** plain language, low cognitive load, mobile-friendly prototype mindset.
- **Reliability:** graceful fallback/demo mode when live AI is unavailable.
- **Performance (MVP):** responses should be fast enough for interactive demo use; avoid unnecessary repeated calls (cache where appropriate).

## 11) Success metrics

### North-star (lagging)
- **% of shared expenses fully settled within 7 days of being added**

### Supporting product metrics (directional / testable)
- Time to understand amount owed/share
- % of users who can explain the split correctly (comprehension)
- % of users who choose a clear next step without moderator help
- % of off-app settlements recorded in the flow
- % of cases flagged as “needs verification” vs resolved
- User trust/calibration (accept correct output, flag unclear/wrong output)

### Guardrail metrics
- No PII/payment-sensitive data captured
- No reminder/nudge/contact-other actions present
- AI mismatch/failure rate on golden set (tracked in AI Evidence Log)

## 12) Risks and mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| AI gives wrong/misleading split explanation | Trust loss, wrong user action | Structured outputs, golden-set checks, “needs verification” state, corrections log |
| Users perceive privacy risk | Low adoption | Strict no-PII/no-payment-credentials policy; clear on-screen boundaries |
| Users still delay action | Weak metric impact | Clear next-step UI, low-friction closure/recording flow |
| Off-app payments remain unrecorded | Stale balances persist | Explicit “mark as settled / paid outside app” path |
| Overclaiming AI certainty | Poor calibration | Show uncertainty and verification prompts when inputs are incomplete |

## 13) Constraints & compliance notes

- This MVP is decision-support only.
- No money movement, no UPI/payment changes, no reminders, no incentives.
- Public evidence only for discovery/evidence artifacts.
- No PII collection (no UPI IDs, bank details, payment screenshots, phone numbers, group-member names).

## 14) Release / demo plan (MVP)

1. Run locally and validate core pages (Discovery Engine, Settle Smart, AI Evidence Log).
2. Deploy Streamlit app with `GEMINI_API_KEY` secret.
3. Run a fresh AI Evidence Log pass (agreement + mismatch review + correction examples).
4. Use deployed links + evidence artifacts for final submission/deck.

## 15) Open questions

- Which user segment shows the highest closure drop-off (flatmates vs trips vs office groups)?
- What minimum input fields are needed for high-confidence AI explanations?
- How often do users need “needs verification” vs direct next-step guidance?
- What real-user test evidence best demonstrates comprehension and trust improvement?
