import pandas as pd
import streamlit as st

st.title("1) Splitwise Competitors")
st.caption("Competitive landscape in India — context for the 7-day settlement metric and MVP positioning")

st.info(
    "**Scope:** Direct bill-splitting apps, payment-app-embedded split features, and informal workarounds. "
    "Market claims are directional (based on 2026 public comparisons, many published by competing apps) — verify on Play Store/App Store before citing in the final deck."
)


st.subheader("Splitwise (from splitwise.com)")
st.caption("Source: https://www.splitwise.com/ (public homepage)")
st.markdown("""
**Content included (from the Splitwise homepage):**

- **Positioning:** “Less stress when sharing expenses” (housemates, trips, groups, friends, family, partners)
- **Core value prop:** track shared expenses/balances, see who owes who, settle up; free for iPhone, Android, and web
- **Key capabilities:** Track balances, Organize expenses, Add expenses easily, Pay friends back (record cash/online payment)
- **Core features:** groups/friends, equal/unequal/%/shares splits, total balances, simplify debts, recurring expenses, offline mode, cloud sync, spending totals, categories, 7+ languages, 100+ currencies, payment integrations
- **Pro features:** receipt scanning, itemization, charts/graphs, currency conversion, expense search, default splits, ad-free, early access
""")
st.subheader("1) Direct group-expense / bill-splitting apps")
competitors = pd.DataFrame([
    {"competitor": "Tricount", "category": "Global / trips", "positioning": "Free, no ads, unlimited expenses; share-by-link groups; multi-currency", "threat_to_Splitwise": "Removes 'everyone must install an app' barrier; strong for one-off trips"},
    {"competitor": "Settle Up", "category": "Global / trips", "positioning": "Offline-first, multi-currency, free tier", "threat_to_Splitwise": "Works in low-network travel; light utility experience"},
    {"competitor": "Splid", "category": "Global / casual", "positioning": "One-off dinners, no sign-up required; paid Plus", "threat_to_Splitwise": "Low-friction for small colleague/friend bills"},
    {"competitor": "Splitkaro", "category": "India-first", "positioning": "Unlimited free, item-wise bill splitting, UPI settlement recording, OCR/paid premium", "threat_to_Splitwise": "India-specific features + no free daily cap"},
    {"competitor": "The Hisaab / Easy Hisab / FairShare / FamZam / Lekhhaa / HisabAI / Niptao", "category": "India-first", "positioning": "Free or low-cost, INR+UPI deep-links, AI receipt scanning, Hindi/Hinglish, guest links", "threat_to_Splitwise": "UPI-native settlement hand-off, free tiers, local language, lower onboarding friction"},
    {"competitor": "Paytm Split Bills", "category": "Payment-embedded", "positioning": "Split bills inside Paytm; unlimited entries, reminders, Paytm UPI settlement", "threat_to_Splitwise": "Settlement happens inside the payment app"},
    {"competitor": "Axio (formerly Walnut)", "category": "Personal finance + splits", "positioning": "Personal expense tracking with Splits feature", "threat_to_Splitwise": "Combines personal budget with shared expenses"},
])
st.dataframe(competitors, use_container_width=True)

st.subheader("2) Embedded features in payment apps (biggest threat in India)")
pay_apps = pd.DataFrame([
    {"app": "Google Pay", "feature": "Split an expense in group chats; payment requests; group balance view", "why_it_matters": "Payer can collect directly inside the app people already use"},
    {"app": "PhonePe", "feature": "Group expense / split bill features inside the app", "why_it_matters": "Same payment-rail convenience; reduces step of opening a separate tracker"},
    {"app": "Paytm", "feature": "Paytm Split Bills", "why_it_matters": "Unlimited free splits + Paytm UPI settlement"},
])
st.dataframe(pay_apps, use_container_width=True)

st.subheader("3) Informal substitutes (often the real competitor)")
st.markdown("""
- **WhatsApp + calculator + UPI screenshots** in the group chat.
- **Cash reimbursement** with no app record.
- **Shared Google Sheets / Excel** for flatmates or recurring bills.
- **Not recording small expenses at all** — leaves balances implicit and memory-based.
""")

st.subheader("Splitwise position vs competitors")
st.markdown("""
| Dimension | Splitwise | India-first / UPI-native competitors |
|---|---|---|
| Core strength | Mature ledger, split types (equal/exact/shares/itemized), group history, brand | UPI deep-links, free unlimited tiers, AI receipt scanning, guest access |
| Money movement | **Does not move money** — user pays in their own UPI/bank app | Many provide UPI deep-links or collect inside the payment app |
| Free tier | Capped free plan; Pro for ads/OCR | Often free and unlimited |
| Where our MVP fits | **Not competing on payments** (constraint). Competes at the *pre-settlement trust & clarity moment*: explaining messy input, flagging ambiguity, and giving the current user a personal next action — without nudging others or incentives. |
""")

st.subheader("Implication for the project")
st.markdown("""
1. Competitors mostly win on **settlement convenience / free limits**, not on **trust in the split or reducing awkwardness**.
2. Our constraints rule out nudges, incentives, and payment/UPI changes — so competing on payment rails is out of scope.
3. Discovery + primary research should test whether **clarity and trust** are the real 7-day bottleneck for the chosen segment, and whether an AI-assisted user-side plan creates value competitors miss.
""")
