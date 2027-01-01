# Splitwise — 7-Day Settlement Closure (NextLeap PMF Graduation Project)

**Product:** Splitwise (India context)  
**North-star metric:** Increase the % of shared expenses fully settled within 7 days of being added.

This repo contains a single Streamlit multipage app (top-nav) for the project:
- **AI Discovery Engine** (public-feedback analysis)
- **AI Evidence Log** (sources, golden set, agreement, failures, rejected/corrected outputs)
- **AI-native MVP: “Settle Smart”** (user-initiated decision-support prototype)
- Supporting PM artifacts (metric decomposition, research, problem definition, testing, risks)

## Live / demo

- Run locally with Streamlit (instructions below).
- Deploy on Streamlit Community Cloud for a shareable link (set `GEMINI_API_KEY` in app secrets).

## Constraints (built into the product)

- No automated reminders/nudges to people who owe money.
- No monetary incentives, rewards, or gamification.
- No changes to payments/UPI.
- MVP does **not** move money, hold payment credentials, or contact anyone on a user's behalf.
- MVP works only from **user-provided input**.
- Uses only permitted public sources; **no logged-in scraping / app scraping**.
- No PII: do not enter UPI IDs, bank details, payment screenshots, phone numbers, or names of people in respondents' groups.

## App pages

```text
app.py
pages/
  01_Splitwise_Competitors.py
  02_Discovery_Engine.py
  03_Metric_Decomposition.py
  04_User_Research.py
  05_Problem_Definition.py
  06_About_Settle_Smart.py
  07_Settle_Smart.py
  08_User_Testing.py
  09_Success_Metrics.py
  10_Risks_and_Mitigation.py
  11_AI_Evidence_Log.py
```

## Key folders

```text
src/        # Gemini wrapper, schemas, prompts, discovery/evidence helpers
data/       # sample feedback, golden set, evidence sources/results/corrections
assets/     # UI images and prototype assets (includes Settle Smart prototype HTML)
docs/       # slide-content .docx drafts and supporting docs
.streamlit/ # local secrets example/config
```

## Architecture

```text
User (browser)
  -> Streamlit multipage app (app.py + pages/*)
      -> UI/pages:
         - Discovery Engine: feedback input + theme synthesis
         - Settle Smart: user-provided expense input + decision-support output
         - AI Evidence Log: sources, golden set, agreement, failures, corrections, export
      -> src/ logic:
         - prompts.py      : prompt/context instructions
         - schemas.py      : Pydantic schemas for structured outputs
         - llm.py          : Gemini API wrapper (key check, retries, structured parsing)
         - discovery.py    : discovery pipeline helpers
         - evidence_log.py : evidence-log utilities (validation/save/load/summary)
      -> Data/assets:
         - data/*          : sample feedback, golden set, evidence JSON/CSV artifacts
         - assets/*        : prototype HTML/images
      -> External (optional):
         - Gemini API (when GEMINI_API_KEY is configured)
         - Fallback/demo behavior when API key is missing or live call fails
```

## Setup (Windows PowerShell)

```powershell
cd "<repo-path>"
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .streamlit\secrets.toml.example .streamlit\secrets.toml
# Edit .streamlit/secrets.toml and set:
# GEMINI_API_KEY="YOUR_KEY"
streamlit run app.py
```

## Demo mode

If `GEMINI_API_KEY` is not set, the app still runs with demo/fallback behavior where available (e.g., sample discovery synthesis / cached MVP mentor-task fallback). Live Gemini analysis requires a valid API key.

## Deploy (Streamlit Community Cloud)

1. Push this repo to GitHub.
2. Create an app on [share.streamlit.io](https://share.streamlit.io).
3. Set **Main file path** to `app.py`.
4. Add in **App settings → Secrets**:

```toml
GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
```

5. Verify the deployed app:
   - Discovery Engine page loads
   - Settle Smart page loads (prototype + optional live AI analysis)
   - AI Evidence Log page loads and can export evidence

## Deliverable mapping

| Deliverable | Where |
|---|---|
| AI Discovery Engine | `Splitwise Competitors` + `Discovery Engine` pages |
| AI Evidence Log | `AI Evidence Log` page |
| AI-native MVP (“Settle Smart”) | `About Settle Smart` + `Settle Smart` pages |
| Supporting PM artifacts | `Metric Decomposition`, `User Research`, `Problem Definition`, `User Testing`, `Success Metrics`, `Risks & Mitigation` pages |
| Slide-content drafts | `docs/*.docx` |

## Safety / privacy

- Do not enter PII or payment-sensitive data (UPI IDs, bank details, payment screenshots, phone numbers, or group-member names).
- The MVP is decision-support only; it does not move money, change UPI/payment flows, send reminders, or contact anyone.
- Public evidence only; no logged-in scraping or app scraping.
