# NL Splitwise — Graduation Project (NextLeap PMF)

**Product:** Splitwise (India context)  
**Business metric:** Increase the % of shared expenses that are fully settled within 7 days of being added.

This repo contains a single Streamlit multipage app that serves as:
- **AI Discovery Engine** (testable)
- **AI Evidence Log**
- **AI-Native MVP** ("Settle Smart")
- **Report/Export helper** for the 10-slide deck

## Constraints (baked into the product)
- No automated reminders/nudges to people who owe money.
- No monetary incentives, rewards, or gamification.
- No changes to payments/UPI.
- MVP does **not** move money, hold payment credentials, or contact anyone on a user's behalf. It works only from user-provided input.
- Uses only publicly accessible sources provided by the user; no logged-in scraping.

## Project structure
```text
app.py
pages/
  1_Discovery_Engine.py
  2_Metric_Decomposition.py
  3_Research_Problem.py
  4_MVP.py
  5_User_Testing.py
  6_Metrics_Risks.py
  7_AI_Evidence_Log.py
  8_Report_Export.py
src/
  llm.py          # Gemini wrapper + structured output parsing
  schemas.py      # Pydantic schemas
  prompts.py      # System prompts / context engineering
  discovery.py    # Discovery pipeline helpers
data/
  sample_feedback.csv
  golden_set.csv
```

## Setup (Windows PowerShell)
```powershell
cd "C:\Users\Daman-Simran\Desktop\NextLeap-PMF-Projects-2026\NextLeap-A2-Splitwise-GP-23-December-2026"
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .streamlit\secrets.toml.example .streamlit\secrets.toml
# Edit .streamlit/secrets.toml and set:
# GEMINI_API_KEY="YOUR_KEY"
streamlit run app.py
```

## Demo mode
If `GEMINI_API_KEY` is not set, the app runs in demo mode using sample/cached outputs (Discovery demo synthesis + MVP demo plan). AI-powered live analysis will show setup instructions.

## Deploy (Streamlit Community Cloud)
1. Push this folder to a **public GitHub repo**.
2. Go to [share.streamlit.io](https://share.streamlit.io) → **Create app**.
3. Select the repo/branch and set **Main file path** to `app.py`.
4. In **App settings → Secrets**, add:
   ```toml
   GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
   ```
5. Deploy and verify:
   - Discovery Engine loads sample CSV and can run analysis.
   - MVP generates a plan for the sample task (mentor test script).
6. Use the deployed URL as your **AI Discovery Engine / MVP / Evidence Log link** in submission.

## Deliverable mapping
| Deliverable | Where |
|---|---|
| AI Discovery Engine link | `Discovery Engine` page |
| AI Evidence Log link | `AI Evidence Log` page |
| Deployed AI-Native MVP link | `Settle Smart` page |
| 10-slide deck | Assembled from evidence across the pages above (final polish in Slides/Figma/Canva) |

## Safety / privacy
- Do not enter UPI IDs, bank details, payment screenshots, phone numbers, or names of people in respondents' groups.
- The MVP generates drafts for the user to copy manually; it does not send messages.
- No payment or messaging integrations are included.
