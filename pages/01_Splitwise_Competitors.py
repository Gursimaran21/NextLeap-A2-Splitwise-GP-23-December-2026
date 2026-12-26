import base64
from pathlib import Path

import pandas as pd
import streamlit as st

_icon = Path(__file__).resolve().parents[1] / "assets" / "Splitwise Competitors Badge.png"
if _icon.exists():
    _b64 = base64.b64encode(_icon.read_bytes()).decode()
    st.markdown(
        f"""
<div style="display:flex;align-items:center;gap:10px;margin-bottom:0;">
  <img src="data:image/png;base64,{_b64}" alt="Splitwise Competitors icon" style="width:56px;height:56px;object-fit:contain;" />
  <h1 style="color:#1CC29F;margin:0;">Splitwise Competitors</h1>
</div>
""",
        unsafe_allow_html=True,
    )
else:
    st.markdown("<h1 style='color:#1CC29F;margin-bottom:0.2rem;'>Splitwise Competitors</h1>", unsafe_allow_html=True)
st.caption("Competitive landscape in India — context for the 7-day settlement metric and MVP positioning")

st.markdown("""
<div style="background:linear-gradient(135deg,#F3FBF8 0%,#F7FCFA 100%);border:1px solid #CFEADF;border-left:6px solid #1CC29F;border-radius:14px;padding:16px 18px;margin:8px 0 14px 0;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
  <div style="display:flex;align-items:flex-start;gap:12px;">
    <div style="width:34px;height:34px;border-radius:10px;background:#FFFFFF;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 34px;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none"><circle cx="12" cy="12" r="8" stroke="#1CC29F" stroke-width="1.8"/><path d="M12 10v6M12 7h.01" stroke="#127A63" stroke-width="1.8" stroke-linecap="round"/></svg>
    </div>
    <div>
      <div style="font-size:12px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:4px;">Scope</div>
      <div style="color:#2F5E57;font-size:13px;line-height:1.75;margin-bottom:8px;">
        Direct bill-splitting apps, payment-app-embedded split features, and informal workarounds.
      </div>
      <div style="background:#FFFDF3;border:1px solid #EFE7C8;border-radius:10px;padding:10px 12px;color:#6A5A1F;font-size:12px;line-height:1.65;">
        <b>Note:</b> Market claims are directional (based on 2026 public comparisons, many published by competing apps) — verify on Play Store/App Store before citing in the final deck.
      </div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)


st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">Splitwise (from splitwise.com)</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:12px;">Public homepage snapshot used as competitor/context reference. <a href="https://www.splitwise.com/" target="_blank" style="color:#127A63;font-weight:700;text-decoration:none;">Source: splitwise.com</a></div>', unsafe_allow_html=True)

st.markdown('''
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin:6px 0 14px 0;">
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">Positioning</div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;">"Less stress when sharing expenses" across housemates, trips, groups, friends, family, and partners.</div>
  </div>
  <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">Core value prop</div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;">Track shared expenses/balances, see who owes who, and settle up. Free for iPhone, Android, and web.</div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">Key capabilities</div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;">Track balances, organize expenses, add expenses easily, and pay friends back (record cash/online payment).</div>
  </div>
  <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">Core features</div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;">Groups/friends, equal/unequal/%/shares splits, total balances, simplify debts, recurring expenses, offline mode, cloud sync, spending totals, categories, 7+ languages, 100+ currencies, payment integrations.</div>
  </div>
  <div style="background:#EAF9F4;border:1px solid #BFE8D8;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">Pro features</div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;">Receipt scanning, itemization, charts/graphs, currency conversion, expense search, default splits, ad-free, early access.</div>
  </div>
</div>
''', unsafe_allow_html=True)



st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">Market Snapshot (Splitwise)</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:12px;">Directional, public-context snapshot (not a market-sizing claim).</div>', unsafe_allow_html=True)
st.markdown('''<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:6px 0 14px 0;">
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;">
    <div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">Category</div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;">Shared-expense tracking / bill-splitting app for groups, trips, housemates, couples, and friends.</div>
  </div>
  <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:16px;padding:16px;">
    <div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">Core user jobs</div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;">Log expenses, split fairly, track balances, and settle up with less awkwardness.</div>
  </div>
  <div style="background:#FFFDF3;border:1px solid #EFE7C8;border-radius:16px;padding:16px;">
    <div style="font-size:11px;font-weight:800;color:#6A5A1F;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">India context</div>
    <div style="color:#5A4F1F;font-size:13px;line-height:1.75;">Common in flatmate/trip/friend groups; actual settlement often happens via UPI/cash outside the app and must be recorded.</div>
  </div>
  <div style="background:#F7FAFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;">
    <div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">Business model</div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;">Freemium: free core product + Splitwise Pro for advanced features (receipt scan, itemization, charts, etc.).</div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;">
    <div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">Platforms</div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;">Web, Android, iOS (public Splitwise homepage positioning).</div>
  </div>
  <div style="background:#EAF9F4;border:1px solid #BFE8D8;border-radius:16px;padding:16px;">
    <div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">Market signal (directional)</div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;">Competition is shifting from “who can split bills” to “who reduces settlement friction” — especially in UPI-heavy India.</div>
  </div>
</div>''', unsafe_allow_html=True)
st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">Competitive Landscape (Splitwise)</h2>', unsafe_allow_html=True)
st.markdown('''<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin:6px 0 14px 0;">
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">1. Global split apps</div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;">Tricount, Settle Up, Splid compete on simplicity, travel use, low-friction sharing, and no-signup/group-link experiences.</div>
  </div>
  <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">2. India-first split apps</div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;">Splitkaro and similar apps compete on INR/UPI familiarity, free unlimited usage, local UX, and quick settlement recording.</div>
  </div>
  <div style="background:#FFFDF3;border:1px solid #EFE7C8;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="font-size:11px;font-weight:800;color:#6A5A1F;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">3. Payment super-apps</div>
    <div style="color:#5A4F1F;font-size:13px;line-height:1.75;">Google Pay/PhonePe/Paytm embed split features where payment already happens, reducing the need for a separate tracker.</div>
  </div>
  <div style="background:#F7FAFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">4. Informal workarounds</div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;">WhatsApp chats, UPI screenshots, mental math, cash, and spreadsheets remain the default "good enough" alternative for many groups.</div>
  </div>
</div>

<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;margin:0 0 14px 0;">
  <div style="font-weight:800;color:#127A63;font-size:14px;margin-bottom:8px;">What this means for Splitwise (India)</div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.75;">
    • Splitwise competes strongly on <b>expense tracking structure</b> and <b>group history</b>.<br>
    • Payment apps compete strongly on <b>settlement convenience</b>.<br>
    • India-first apps compete on <b>local fit + free positioning</b>.<br>
    • The open gap for this project: <b>clarity/trust/user-side closure</b> when an expense is still not fully settled within 7 days.
  </div>
</div>''', unsafe_allow_html=True)



st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">Two Key Challengers Competing with Splitwise</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:12px;">Detailed challenger profiles (directional, public-context comparison).</div>', unsafe_allow_html=True)

st.markdown('''<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:12px;margin:6px 0 14px 0;">
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:18px;padding:18px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:12px;">
      <div>
        <div style="font-size:11px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.35px;">Challenger 1</div>
        <div style="font-weight:900;color:#127A63;font-size:22px;line-height:1.2;">Tricount</div>
      </div>
      <div style="font-size:10px;font-weight:800;color:#127A63;background:#E8F8F2;border:1px solid #D7EFE7;border-radius:999px;padding:5px 10px;">Global split app</div>
    </div>
    <div style="margin-bottom:10px;"><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;margin-bottom:4px;">Overview</div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">A group expense-splitting app popular for trips and casual groups, focused on quick setup and low-friction sharing.</div></div>
    <div style="margin-bottom:10px;"><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;margin-bottom:4px;">Target users / use cases</div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">Friends on trips, one-off events, mixed groups where not everyone wants to create a full account/setup.</div></div>
    <div style="margin-bottom:10px;"><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;margin-bottom:4px;">Strengths</div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">• Low onboarding friction (share/link-based collaboration)<br>• Good for short-lived groups and travel<br>• Simple expense logging and split visibility</div></div>
    <div style="margin-bottom:10px;"><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;margin-bottom:4px;">Limitations vs Splitwise</div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">• Weaker long-term habit/network in some friend circles<br>• Less “default” for ongoing household ledgers<br>• Not India-UPI-native in the same way as payment apps</div></div>
    <div style="margin-bottom:10px;"><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;margin-bottom:4px;">Pressure on Splitwise</div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">Competes on convenience and fast group setup, especially when users want “just split this trip” without heavy setup.</div></div>
    <div style="background:#FFFDF3;border:1px solid #EFE7C8;border-radius:12px;padding:12px;"><div style="font-size:11px;font-weight:800;color:#6A5A1F;text-transform:uppercase;margin-bottom:4px;">Relevance to 7-day settlement metric</div><div style="color:#5A4F1F;font-size:12.5px;line-height:1.7;">Can reduce setup friction, but does not fully solve ambiguity/trust/confirmation gaps that delay final settlement.</div></div>
  </div>

  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:18px;padding:18px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:12px;">
      <div>
        <div style="font-size:11px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.35px;">Challenger 2</div>
        <div style="font-weight:900;color:#127A63;font-size:22px;line-height:1.2;">Google Pay (Split/Group expenses)</div>
      </div>
      <div style="font-size:10px;font-weight:800;color:#6A5A1F;background:#FFFDF3;border:1px solid #EFE7C8;border-radius:999px;padding:5px 10px;">India/payment challenger</div>
    </div>
    <div style="margin-bottom:10px;"><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;margin-bottom:4px;">Overview</div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">A payment app with embedded split/group expense features, positioned where users already communicate and pay.</div></div>
    <div style="margin-bottom:10px;"><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;margin-bottom:4px;">Target users / use cases</div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">India UPI users splitting everyday bills, group spends, and quick reimbursements inside an existing payment flow.</div></div>
    <div style="margin-bottom:10px;"><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;margin-bottom:4px;">Strengths</div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">• Payment and split in the same ecosystem<br>• High distribution and daily-use habit in India<br>• Lower “app switching” friction for settlement</div></div>
    <div style="margin-bottom:10px;"><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;margin-bottom:4px;">Limitations vs Splitwise</div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">• Split tracking may feel secondary to payments<br>• Less rich cross-context expense ledger experience<br>• Group history/expense organization depth can be weaker for complex cases</div></div>
    <div style="margin-bottom:10px;"><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;margin-bottom:4px;">Pressure on Splitwise</div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">Competes on UPI-native convenience: users can request/settle closer to the moment of payment.</div></div>
    <div style="background:#FFFDF3;border:1px solid #EFE7C8;border-radius:12px;padding:12px;"><div style="font-size:11px;font-weight:800;color:#6A5A1F;text-transform:uppercase;margin-bottom:4px;">Relevance to 7-day settlement metric</div><div style="color:#5A4F1F;font-size:12.5px;line-height:1.7;">Improves payment convenience, but still may not resolve unclear splits, missing confirmations, or “already paid but not recorded” confusion.</div></div>
  </div>
</div>''', unsafe_allow_html=True)

st.markdown("<h2 style='color:#1CC29F;margin:10px 0 6px 0;'>1) Direct group-expense / bill-splitting apps</h2>", unsafe_allow_html=True)
competitors = [
    ("Tricount", "Global / trips", "Free, no ads, unlimited expenses; share-by-link groups; multi-currency", "Removes 'everyone must install an app' barrier; strong for one-off trips"),
    ("Settle Up", "Global / trips", "Offline-first, multi-currency, free tier", "Works in low-network travel; light utility experience"),
    ("Splid", "Global / casual", "One-off dinners, no sign-up required; paid Plus", "Low-friction for small colleague/friend bills"),
    ("Splitkaro", "India-first", "Unlimited free, item-wise bill splitting, UPI settlement recording, OCR/paid premium", "India-specific features + no free daily cap"),
    ("The Hisaab / Easy Hisab / FairShare / FamZam / Lekhhaa / HisabAI / Niptao", "India-first", "Free or low-cost, INR+UPI deep-links, AI receipt scanning, Hindi/Hinglish, guest links", "UPI-native settlement hand-off, free tiers, local language, lower onboarding friction"),
    ("Paytm Split Bills", "Payment-embedded", "Split bills inside Paytm; unlimited entries, reminders, Paytm UPI settlement", "Settlement happens inside the payment app"),
    ("Axio (formerly Walnut)", "Personal finance + splits", "Personal expense tracking with Splits feature", "Combines personal budget with shared expenses"),
    ("Kittysplit", "Global / no-signup", "Simple web-based expense splitter; easy event/trip sharing with minimal setup", "Very low-friction for one-time groups that do not want a full app workflow"),
]

cards = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:12px;margin:8px 0 16px 0;">'
for name, cat, pos, threat in competitors:
    if "India" in cat:
        badge_bg, badge_color, accent = "#E8F8F2", "#127A63", "#1CC29F"
    elif "Payment" in cat or "Personal" in cat:
        badge_bg, badge_color, accent = "#FFFDF3", "#6A5A1F", "#D8C77A"
    else:
        badge_bg, badge_color, accent = "#F7FAFF", "#3A6EA5", "#BFD3EA"
    cards += f"""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:18px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);min-height:220px;">
  <div style="display:flex;align-items:flex-start;justify-content:space-between;gap:10px;margin-bottom:12px;">
    <div style="font-weight:800;color:#127A63;font-size:17px;line-height:1.3;">{name}</div>
    <div style="font-size:10px;font-weight:800;color:{badge_color};background:{badge_bg};border:1px solid #D7EFE7;border-radius:999px;padding:4px 9px;white-space:nowrap;">{cat}</div>
  </div>
  <div style="margin-bottom:10px;">
    <div style="font-size:10px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:4px;">Positioning</div>
    <div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">{pos}</div>
  </div>
  <div style="background:#FFF8F2;border:1px solid #F3DFC9;border-left:4px solid #E6A06A;border-radius:10px;padding:10px 12px;">
    <div style="font-size:10px;font-weight:800;color:#A35A1F;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:4px;">Threat to Splitwise</div>
    <div style="color:#6A4A2F;font-size:12px;line-height:1.65;">{threat}</div>
  </div>
</div>"""
cards += "</div>"
st.markdown(cards, unsafe_allow_html=True)

st.subheader("2) Embedded features in payment apps (biggest threat in India)")
pay_apps = pd.DataFrame([
    {"app": "Google Pay", "feature": "Split an expense in group chats; payment requests; group balance view", "why_it_matters": "Payer can collect directly inside the app people already use"},
    {"app": "PhonePe", "feature": "Group expense / split bill features inside the app", "why_it_matters": "Same payment-rail convenience; reduces step of opening a separate tracker"},
    {"app": "Paytm", "feature": "Paytm Split Bills", "why_it_matters": "Unlimited free splits + Paytm UPI settlement"},
])
st.dataframe(pay_apps, use_container_width=True)


st.subheader("Other competitors to mention (quick view)")
st.markdown('''
- **Splitkaro (India):** UPI-focused bill splitting/settlement recording; competes on local fit and free positioning.
- **Settle Up:** travel-friendly splitter with simple group flows and multi-currency support.
- **Splid:** lightweight group expense app for quick trips/events with low setup friction.
- **PhonePe / Paytm split features:** embedded split flows inside payment apps, closer to actual settlement.
- **Axio (Walnut) and finance apps:** combine personal finance tracking with shared-expense features.
- **Manual methods (WhatsApp/Sheets/cash):** no app overhead, but weak clarity, history, and closure tracking.
''')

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


st.subheader("4) Feature comparison (high-level)")
feature_cmp = pd.DataFrame([
    {"Capability": "Shared expense tracking & balances", "Splitwise": "Strong", "UPI/payment apps": "Basic/varies", "India-first split apps": "Strong", "Manual (WhatsApp/Sheets)": "Weak"},
    {"Capability": "Equal/unequal/shares/percent splits", "Splitwise": "Strong", "UPI/payment apps": "Basic", "India-first split apps": "Strong", "Manual (WhatsApp/Sheets)": "Manual effort"},
    {"Capability": "Settle-up/payment convenience (India)", "Splitwise": "Record only", "UPI/payment apps": "Very strong", "India-first split apps": "UPI deep-link/record", "Manual (WhatsApp/Sheets)": "UPI screenshot/cash"},
    {"Capability": "Free unlimited usage", "Splitwise": "Limited (free tier caps)", "UPI/payment apps": "Usually free", "India-first split apps": "Often free", "Manual (WhatsApp/Sheets)": "Free"},
    {"Capability": "Receipt scan / itemization", "Splitwise": "Pro", "UPI/payment apps": "Rare/varies", "India-first split apps": "Some apps", "Manual (WhatsApp/Sheets)": "No"},
    {"Capability": "Group history / audit trail", "Splitwise": "Strong", "UPI/payment apps": "Limited", "India-first split apps": "Moderate", "Manual (WhatsApp/Sheets)": "Messy"},
    {"Capability": "Trust/clarity when details are messy", "Splitwise": "Partial (manual edits)", "UPI/payment apps": "Low", "India-first split apps": "Low/varies", "Manual (WhatsApp/Sheets)": "Very low"},
    {"Capability": "7-day settlement planning (user-side)", "Splitwise": "No dedicated workflow", "UPI/payment apps": "No", "India-first split apps": "No", "Manual (WhatsApp/Sheets)": "No"},
])
st.dataframe(feature_cmp, use_container_width=True)

st.subheader("5) Why users still choose Splitwise (despite alternatives)")
st.markdown('''
- **Familiarity & network effect:** groups already exist on Splitwise; switching means moving everyone.
- **Cross-platform habit:** works for mixed iOS/Android/web groups.
- **Strong split logic:** supports common and complex split cases better than manual methods.
- **Readable history:** balances and expense history are easier to audit than chat threads.
- **Travel/group use case fit:** especially useful for trips and recurring shared households.
''')

st.subheader("6) Where competitors are stronger (India context)")
st.markdown('''
- **UPI-native settlement flow:** payment apps reduce "track here, pay there" friction.
- **Free/unlimited positioning:** some India-first apps market no caps as a key advantage.
- **Low onboarding friction:** guest links / no-signup flows can work better for one-off groups.
- **Local language and India-first UX:** some competitors emphasize INR/UPI/Hinglish/local needs.
- **Fast capture features:** AI receipt scanning / itemization in free or cheaper tiers (claims vary).
''')

st.subheader("7) Gaps / opportunity for Settle Smart (within constraints)")
st.markdown('''
| Observed gap | Why it matters for 7-day settlement | Settle Smart opportunity (constraint-safe) |
|---|---|---|
| Messy inputs create confusion | Users delay action when they do not trust the split | Parse messy notes into structured expense summary |
| Ambiguity is not surfaced clearly | Unclear cases stay unresolved | Flag missing info/assumptions and ask user to verify |
| No user-side closure plan | Users know balance but not next step | 7-day checklist with user-only actions |
| Settlement status is mentally tracked | "I thought it was settled" persists | Case status: needs review / clarified / ready / settled |
| People avoid awkward follow-up | Delays closure beyond 7 days | Manual-copy draft (user sends themselves; no auto-send) |
''')

st.subheader("8) Competitive takeaway for this project")
st.markdown('''
- **Do not compete on:** payments, UPI rails, reminders, nudges, rewards, or social pressure.
- **Compete on:** clarity, trust, and user-side settlement planning.
- **Positioning:** "Splitwise helps track and split. Settle Smart helps you close the loop within 7 days when details are messy."
- **Validation question:** Is ambiguity/trust (not just payment convenience) a major reason expenses remain unsettled after 7 days?
''')
