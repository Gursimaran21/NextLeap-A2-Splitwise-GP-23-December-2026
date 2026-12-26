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





st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">Global competitors of Splitwise</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:12px;">Global alternatives users compare with Splitwise. Country/origin labels are directional; verify latest product details before final deck.</div>', unsafe_allow_html=True)
global_comp = [
    ("Tricount", "Belgium", "Trip/group expense splitter with easy sharing and low-friction collaboration.", "Simple shared-group experience; good for travel/events.", "Pressures Splitwise on onboarding and quick group setup."),
    ("Settle Up", "Czech Republic", "Group expense tracker focused on shared costs and travel scenarios.", "Offline-friendly/travel use cases and straightforward splitting.", "Competes for casual group trips where lightweight UX matters."),
    ("Splid", "Germany", "Minimal expense-splitting app for groups and trips.", "Very low setup friction; quick entry for one-off groups.", "Wins when users want fast splitting without full product depth."),
    ("Kittysplit", "Germany", "Web-based expense splitter for events/trips.", "No heavy setup; easy link sharing for temporary groups.", "Competes on convenience for occasional/shared-event use."),
    ("Splittr", "Austria", "Expense splitting app for trips and shared activities.", "Simple mobile-first splitting for small groups.", "Alternative for users who find Splitwise heavier than needed."),
    ("Spliit", "France", "Lightweight bill-splitting alternative for group expenses.", "Simple UI and quick shared-expense tracking.", "Competes for basic split use cases with minimal complexity."),
    ("Splitser", "Netherlands", "Group expense splitter for trips, households, and shared activities.", "Simple shared-balance tracking with local/global usability.", "Competes as another low-friction alternative for everyday group expense tracking."),
    ("Group Xpense", "United States (directional)", "Group expense management app for shared spending.", "Basic shared-expense tracking and group visibility.", "Competes in the long tail of simple split-tracking apps."),
]
cards = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:12px;margin:8px 0 16px 0;">'
for name, country, overview, strength, pressure in global_comp:
    cards += '<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);min-height:220px;">'
    cards += f'<div style="display:flex;align-items:flex-start;justify-content:space-between;gap:10px;margin-bottom:10px;"><div style="font-weight:800;color:#127A63;font-size:16px;line-height:1.3;">{name}</div><div style="font-size:10px;font-weight:800;color:#3A6EA5;background:#F7FAFF;border:1px solid #D7EFE7;border-radius:999px;padding:4px 9px;white-space:nowrap;">{country}</div></div>'
    cards += f'<div style="margin-bottom:8px;"><div style="font-size:10px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:3px;">Overview</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">{overview}</div></div>'
    cards += f'<div style="margin-bottom:8px;"><div style="font-size:10px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:3px;">Strength</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">{strength}</div></div>'
    cards += f'<div style="background:#FFF8F2;border:1px solid #F3DFC9;border-left:4px solid #E6A06A;border-radius:10px;padding:10px 12px;"><div style="font-size:10px;font-weight:800;color:#A35A1F;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:3px;">Pressure on Splitwise</div><div style="color:#6A4A2F;font-size:12px;line-height:1.65;">{pressure}</div></div>'
    cards += '</div>'
cards += "</div>"
st.markdown(cards, unsafe_allow_html=True)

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

st.markdown("<h2 style='color:#1CC29F;margin:10px 0 6px 0;'>2) Embedded features in payment apps (biggest threat in India)</h2>", unsafe_allow_html=True)
pay_apps = [
    ("Google Pay", "Split an expense in group chats; payment requests; group balance view", "Payer can collect directly inside the app people already use", "#E8F8F2"),
    ("PhonePe", "Group expense / split bill features inside the app", "Same payment-rail convenience; reduces step of opening a separate tracker", "#F7FAFF"),
    ("Paytm", "Paytm Split Bills", "Unlimited free splits + Paytm UPI settlement", "#FFFDF3"),
]
cards = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:12px;margin:8px 0 16px 0;">'
for app, feature, why, bg in pay_apps:
    cards += f"""<div style="background:{bg};border:1px solid #D7EFE7;border-radius:18px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);min-height:200px;">
  <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:12px;">
    <div style="font-weight:800;color:#127A63;font-size:18px;line-height:1.2;">{app}</div>
    <div style="font-size:10px;font-weight:800;color:#6A5A1F;background:#FFFFFF;border:1px solid #D7EFE7;border-radius:999px;padding:4px 9px;">Payment app</div>
  </div>
  <div style="margin-bottom:10px;">
    <div style="font-size:10px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:4px;">Embedded split feature</div>
    <div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">{feature}</div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #E6F3EE;border-left:4px solid #1CC29F;border-radius:10px;padding:10px 12px;">
    <div style="font-size:10px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:4px;">Why it matters</div>
    <div style="color:#2F5E57;font-size:12px;line-height:1.65;">{why}</div>
  </div>
</div>"""
cards += "</div>"
st.markdown(cards, unsafe_allow_html=True)


st.markdown("<h2 style='color:#1CC29F;margin:10px 0 6px 0;'>Other competitors to mention (quick view)</h2>", unsafe_allow_html=True)
others = [
    ("PhonePe / Paytm split features", "Embedded split flows inside payment apps, closer to actual settlement.", "#FFFDF3"),
    ("Axio (Walnut) and finance apps", "Combine personal finance tracking with shared-expense features.", "#FFFDF3"),
    ("Manual methods (WhatsApp/Sheets/cash)", "No app overhead, but weak clarity, history, and closure tracking.", "#FFF8F7"),
]
cards = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin:8px 0 12px 0;">'
for name, desc, bg in others:
    cards += f"""<div style="background:{bg};border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
  <div style="font-weight:800;color:#127A63;font-size:14px;line-height:1.35;margin-bottom:6px;">{name}</div>
  <div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">{desc}</div>
</div>"""
cards += "</div>"
st.markdown(cards, unsafe_allow_html=True)

indian_comp = [
    ("Splitkaro", "India-first bill splitting app", "UPI-oriented settlement flows, group splits, and local-use positioning.", "Competes on India fit and free/low-friction everyday splitting."),
    ("goDutch", "India-focused group payments/splitting product (example)", "Known in India context for shared payments/split experiences.", "Shows local demand for payment-adjacent splitting; verify current product status/features."),
    ("The Hisaab", "Indian expense-splitting/hisaab tracker", "Simple shared-expense tracking with local familiar framing ('hisaab').", "Competes on simplicity and local language/context fit."),
    ("Easy Hisab", "Lightweight hisaab/split tracker", "Basic group-expense tracking for day-to-day use.", "Competes for users who want a simple local alternative to heavier apps."),
    ("FairShare", "Group expense splitter (India-facing example)", "Shared-expense tracking and split clarity for groups.", "Competes on straightforward split workflows and accessibility."),
    ("FamZam", "Group/family expense tracking app", "Household/group-oriented expense management and sharing.", "Competes in recurring flatmate/family use cases."),
    ("Lekhhaa", "Expense/hisaab tracking app", "Local-context record keeping for shared/personal expenses.", "Competes on familiar bookkeeping mental model."),
    ("HisabAI", "AI-branded hisab/expense app (example)", "Positions around smarter/assisted expense handling.", "Signals AI-assisted convenience expectations in Indian splitter space."),
    ("Niptao", "Indian settlement/hisaab app (example)", "Focus on settling/closing dues in local context.", "Competes near the closure/settlement-clarity moment relevant to this project."),
    ("Splito", "India-facing group expense splitter (example)", "Simple bill splitting and shared-expense tracking for small groups.", "Competes for users looking for a lightweight local split app; verify current availability/features."),
]
icards = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin:6px 0 16px 0;">'
for name, cat, detail, pressure in indian_comp:
    icards += f"""<div style="background:#F7FFFC;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
  <div style="display:flex;align-items:flex-start;justify-content:space-between;gap:8px;margin-bottom:8px;">
    <div style="font-weight:800;color:#127A63;font-size:14px;line-height:1.3;">{name}</div>
    <div style="font-size:10px;font-weight:800;color:#127A63;background:#E8F8F2;border:1px solid #D7EFE7;border-radius:999px;padding:4px 8px;white-space:nowrap;">India</div>
  </div>
  <div style="font-size:10px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:3px;">What it is</div>
  <div style="color:#2F5E57;font-size:12.5px;line-height:1.65;margin-bottom:8px;">{cat}</div>
  <div style="font-size:10px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:3px;">Typical angle</div>
  <div style="color:#2F5E57;font-size:12.5px;line-height:1.65;margin-bottom:8px;">{detail}</div>
  <div style="background:#FFFFFF;border:1px solid #E6F3EE;border-left:4px solid #1CC29F;border-radius:10px;padding:8px 10px;">
    <div style="font-size:10px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:3px;">Why it matters</div>
    <div style="color:#2F5E57;font-size:12px;line-height:1.6;">{pressure}</div>
  </div>
</div>"""
icards += "</div><div style='color:#5F7C76;font-size:11.5px;line-height:1.6;margin:-4px 0 16px 0;'>Directional examples. Verify current availability, features, and positioning before final deck claims.</div>"
st.markdown(icards, unsafe_allow_html=True)


st.markdown("<h2 style='color:#1CC29F;margin:10px 0 6px 0;'>3) Informal substitutes (often the real competitor)</h2>", unsafe_allow_html=True)
informal = [
    ("WhatsApp + calculator + UPI screenshots", "Common in friend/group chats: split in messages, calculate manually, and confirm via screenshots.", "Fast and familiar, but messy and hard to audit later.", "#FFF8F7"),
    ("Cash reimbursement", "One person pays now, others return cash later with no shared ledger.", "No app needed, but no reliable record or closure trail.", "#FFFDF3"),
    ("Shared Google Sheets / Excel", "Manual tracker for flatmates or recurring bills.", "Flexible and transparent, but high effort and easy to drift.", "#F7FAFF"),
    ("Not recording small expenses at all", "Small spends stay informal and memory-based.", "Lowest effort now, but creates ambiguity and delayed settlement.", "#F7FFFC"),
]
icards = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin:8px 0 16px 0;">'
for title, desc, risk, bg in informal:
    icards += f'<div style="background:{bg};border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);min-height:170px;">'
    icards += f'<div style="font-weight:800;color:#127A63;font-size:14px;line-height:1.4;margin-bottom:8px;">{title}</div>'
    icards += f'<div style="color:#2F5E57;font-size:12.5px;line-height:1.7;margin-bottom:10px;">{desc}</div>'
    icards += f'<div style="background:#FFFFFF;border:1px solid #E6F3EE;border-left:4px solid #E6A06A;border-radius:10px;padding:9px 10px;">'
    icards += f'<div style="font-size:10px;font-weight:800;color:#A35A1F;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:3px;">Why it falls short</div>'
    icards += f'<div style="color:#6A4A2F;font-size:12px;line-height:1.6;">{risk}</div></div></div>'
icards += "</div>"
st.markdown(icards, unsafe_allow_html=True)

st.markdown("<h2 style='color:#1CC29F;margin:10px 0 6px 0;'>Splitwise position vs competitors</h2>", unsafe_allow_html=True)
rows = [
    ("Core strength", "Mature ledger, split types (equal/exact/shares/itemized), group history, brand", "UPI deep-links, free unlimited tiers, AI receipt scanning, guest access"),
    ("Money movement", "<b>Does not move money</b> — user pays in their own UPI/bank app", "Many provide UPI deep-links or collect inside the payment app"),
    ("Free tier", "Capped free plan; Pro for ads/OCR", "Often free and unlimited"),
    ("Where our MVP fits", "<b>Not competing on payments</b> (constraint). Competes at the <i>pre-settlement trust & clarity moment</i>: explaining messy input, flagging ambiguity, and giving the current user a personal next action — without nudging others or incentives.", "Mostly compete on settlement convenience / free limits, not trust/clarity/closure support"),
]
cards = '<div style="display:grid;gap:10px;margin:8px 0 16px 0;">'
for dim, sw, comp in rows:
    cards += '<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:14px 16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">'
    cards += f'<div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:10px;">{dim}</div>'
    cards += '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px;">'
    cards += f'<div style="background:#F7FFFC;border:1px solid #D7EFE7;border-radius:12px;padding:12px;"><div style="font-size:10px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:4px;">Splitwise</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">{sw}</div></div>'
    cards += f'<div style="background:#FFFDF3;border:1px solid #EFE7C8;border-radius:12px;padding:12px;"><div style="font-size:10px;font-weight:800;color:#6A5A1F;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:4px;">India-first / UPI-native competitors</div><div style="color:#5A4F1F;font-size:12.5px;line-height:1.7;">{comp}</div></div>'
    cards += '</div></div>'
cards += '</div>'
st.markdown(cards, unsafe_allow_html=True)

st.markdown("<h2 style='color:#1CC29F;margin:10px 0 6px 0;'>Implication for the project</h2>", unsafe_allow_html=True)
implications = [
    ("Competitors win on convenience/free limits", "Most alternatives win on <b>settlement convenience / free limits</b>, not on <b>trust in the split</b> or <b>reducing awkwardness</b>."),
    ("Constraints rule out payment-rail competition", "Nudges, incentives, and payment/UPI changes are out of scope, so this project should not compete on payment rails."),
    ("Test the real 7-day bottleneck", "Discovery + primary research should test whether <b>clarity and trust</b> are the real 7-day bottleneck for the chosen segment, and whether an AI-assisted user-side plan creates value competitors miss."),
]
cards = '<div style="display:grid;gap:10px;margin:8px 0 16px 0;">'
for i, (title, body) in enumerate(implications, start=1):
    cards += '<div style="display:flex;gap:14px;align-items:flex-start;background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:14px 16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">'
    cards += f'<div style="min-width:32px;height:32px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;color:#127A63;font-weight:800;display:flex;align-items:center;justify-content:center;font-size:13px;">{i}</div>'
    cards += f'<div><div style="font-weight:800;color:#127A63;font-size:14px;line-height:1.35;margin-bottom:4px;">{title}</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">{body}</div></div>'
    cards += '</div>'
cards += '</div>'
st.markdown(cards, unsafe_allow_html=True)

st.markdown("<h2 style='color:#1CC29F;margin:10px 0 6px 0;'>4) Feature comparison (high-level)</h2>", unsafe_allow_html=True)
st.markdown("<div style='color:#5F7C76;font-size:13px;margin-bottom:12px;'>Directional comparison across the main alternatives. Focus: where Splitwise is strong vs where the 7-day settlement gap remains.</div>", unsafe_allow_html=True)

feat_rows = [
    ("Shared expense tracking & balances", "Strong", "Strong", "Basic/varies", "Weak"),
    ("Equal/unequal/shares/percent splits", "Strong", "Strong", "Basic", "Manual effort"),
    ("Settle-up/payment convenience (India)", "Record only", "UPI deep-link/record", "Very strong", "UPI screenshot/cash"),
    ("Free unlimited usage", "Limited (free tier caps)", "Often free", "Usually free", "Free"),
    ("Receipt scan / itemization", "Pro", "Some apps", "Rare/varies", "No"),
    ("Group history / audit trail", "Strong", "Moderate", "Limited", "Messy"),
    ("Trust/clarity when details are messy", "Partial (manual edits)", "Low/varies", "Low", "Very low"),
    ("7-day settlement planning (user-side)", "No dedicated workflow", "No", "No", "No"),
]

def pill(val):
    v = val.lower()
    if v.startswith('yes') or v.startswith('strong') or v == 'free' or v.startswith('usually free') or v.startswith('often free') or v.startswith('very strong'):
        bg, fg, bd = '#E8F8F2', '#127A63', '#CFEADF'
    elif 'partial' in v or 'pro' in v or 'limited' in v or 'manual' in v or 'record' in v or 'moderate' in v or 'some' in v or 'basic' in v or 'varies' in v or 'upi' in v or 'link' in v:
        bg, fg, bd = '#FFFDF3', '#6A5A1F', '#EFE7C8'
    elif v.startswith('no') or v.startswith('weak') or v.startswith('low') or v.startswith('very low') or v.startswith('messy'):
        bg, fg, bd = '#FFF8F7', '#A35A1F', '#F3DFC9'
    else:
        bg, fg, bd = '#F7FAFF', '#5F7C76', '#E3EDF5'
    return f"<span style='display:inline-block;background:{bg};color:{fg};border:1px solid {bd};border-radius:999px;padding:5px 10px;font-size:11px;font-weight:700;white-space:nowrap;'>{val}</span>"

legend = "<div style='display:flex;flex-wrap:wrap;gap:8px;margin:0 0 12px 0;'>"
legend += "<span style='background:#E8F8F2;color:#127A63;border:1px solid #CFEADF;border-radius:999px;padding:4px 10px;font-size:11px;font-weight:700;'>Strong / available</span>"
legend += "<span style='background:#FFFDF3;color:#6A5A1F;border:1px solid #EFE7C8;border-radius:999px;padding:4px 10px;font-size:11px;font-weight:700;'>Partial / varies / manual</span>"
legend += "<span style='background:#FFF8F7;color:#A35A1F;border:1px solid #F3DFC9;border-radius:999px;padding:4px 10px;font-size:11px;font-weight:700;'>Weak / missing</span>"
legend += "</div>"
st.markdown(legend, unsafe_allow_html=True)

cards = '<div style="display:grid;gap:10px;margin:0 0 10px 0;">'
for cap, sw, india, pay, sheets in feat_rows:
    focus = ('7-day' in cap) or ('messy' in cap.lower())
    border = '#E6A06A' if focus else '#D7EFE7'
    bg = '#FFFDFB' if focus else '#FFFFFF'
    badge = "<span style='margin-left:8px;font-size:10px;font-weight:800;color:#A35A1F;background:#FFF3EA;border:1px solid #F3DFC9;border-radius:999px;padding:3px 8px;'>Project gap</span>" if focus else ""
    cards += f"<div style='background:{bg};border:1px solid {border};border-radius:16px;padding:14px 16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);'>"
    cards += f"<div style='font-weight:800;color:#127A63;font-size:13.5px;line-height:1.4;margin-bottom:10px;'>{cap}{badge}</div>"
    cards += "<div style='display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:10px;'>"
    cards += f"<div style='background:#F7FFFC;border:1px solid #E6F3EE;border-radius:12px;padding:10px;'><div style='font-size:10px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;'>Splitwise</div>{pill(sw)}</div>"
    cards += f"<div style='background:#F7FAFF;border:1px solid #E6EEF5;border-radius:12px;padding:10px;'><div style='font-size:10px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;'>India-first split apps</div>{pill(india)}</div>"
    cards += f"<div style='background:#FFFDF3;border:1px solid #F2EBCF;border-radius:12px;padding:10px;'><div style='font-size:10px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;'>UPI/payment apps</div>{pill(pay)}</div>"
    cards += f"<div style='background:#FFF8F7;border:1px solid #F6E3DD;border-radius:12px;padding:10px;'><div style='font-size:10px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;'>Manual (WhatsApp/Sheets)</div>{pill(sheets)}</div>"
    cards += "</div></div>"
cards += "</div>"
st.markdown(cards, unsafe_allow_html=True)
st.caption("Comparison is directional/high-level; verify current feature availability before final deck claims.")

st.markdown("<h2 style='color:#1CC29F;margin:10px 0 6px 0;'>5) Why users still choose Splitwise (despite alternatives)</h2>", unsafe_allow_html=True)
reasons = [
    ("Familiarity & network effect", "Groups already exist on Splitwise; switching means moving everyone."),
    ("Cross-platform habit", "Works for mixed iOS/Android/web groups."),
    ("Strong split logic", "Supports common and complex split cases better than manual methods."),
    ("Readable history", "Balances and expense history are easier to audit than chat threads."),
    ("Travel/group use case fit", "Especially useful for trips and recurring shared households."),
]
cards = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:8px 0 16px 0;">'
for title, desc in reasons:
    cards += f'<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);"><div style="font-weight:800;color:#127A63;font-size:14px;line-height:1.35;margin-bottom:6px;">{title}</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">{desc}</div></div>'
cards += '</div>'
st.markdown(cards, unsafe_allow_html=True)

st.markdown("<h2 style='color:#1CC29F;margin:10px 0 6px 0;'>6) Where competitors are stronger (India context)</h2>", unsafe_allow_html=True)
strengths = [
    ("UPI-native settlement flow", "Payment apps reduce \"track here, pay there\" friction.", "#FFFDF3"),
    ("Free/unlimited positioning", "Some India-first apps market no caps as a key advantage.", "#E8F8F2"),
    ("Low onboarding friction", "Guest links / no-signup flows can work better for one-off groups.", "#F7FAFF"),
    ("Local language and India-first UX", "Some competitors emphasize INR/UPI/Hinglish/local needs.", "#F7FFFC"),
    ("Fast capture features", "AI receipt scanning / itemization in free or cheaper tiers (claims vary).", "#FFF8F7"),
]
cards = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:8px 0 16px 0;">'
for title, desc, bg in strengths:
    cards += f'<div style="background:{bg};border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);"><div style="font-weight:800;color:#127A63;font-size:14px;line-height:1.35;margin-bottom:6px;">{title}</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">{desc}</div></div>'
cards += '</div>'
st.markdown(cards, unsafe_allow_html=True)

st.markdown("<h2 style='color:#1CC29F;margin:10px 0 6px 0;'>7) Gaps / opportunity for Settle Smart (within constraints)</h2>", unsafe_allow_html=True)
gaps = [
    ("Messy inputs create confusion", "Users delay action when they do not trust the split.", "Parse messy notes into a structured expense summary."),
    ("Ambiguity is not surfaced clearly", "Unclear cases stay unresolved.", "Flag missing info/assumptions and ask the user to verify."),
    ("No user-side closure plan", "Users know the balance but not the next step.", "Provide a 7-day checklist with user-only actions."),
    ("Settlement status is mentally tracked", "\"I thought it was settled\" persists.", "Case status: needs review / clarified / ready / settled."),
    ("People avoid awkward follow-up", "Delays closure beyond 7 days.", "Manual-copy draft (user sends themselves; no auto-send)."),
]
cards = '<div style="display:grid;gap:10px;margin:8px 0 16px 0;">'
for gap, why, opp in gaps:
    cards += '<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:14px 16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">'
    cards += f'<div style="font-weight:800;color:#127A63;font-size:14px;line-height:1.35;margin-bottom:10px;">{gap}</div>'
    cards += '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;">'
    cards += f'<div style="background:#FFF8F7;border:1px solid #F3DFC9;border-radius:12px;padding:10px 12px;"><div style="font-size:10px;font-weight:800;color:#A35A1F;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:4px;">Why it matters for 7-day settlement</div><div style="color:#6A4A2F;font-size:12.5px;line-height:1.7;">{why}</div></div>'
    cards += f'<div style="background:#F7FFFC;border:1px solid #D7EFE7;border-left:4px solid #1CC29F;border-radius:12px;padding:10px 12px;"><div style="font-size:10px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:4px;">Settle Smart opportunity (constraint-safe)</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">{opp}</div></div>'
    cards += '</div></div>'
cards += '</div>'
st.markdown(cards, unsafe_allow_html=True)

st.markdown("<h2 style='color:#1CC29F;margin:10px 0 6px 0;'>8) Competitive takeaway for this project</h2>", unsafe_allow_html=True)
takeaways = [
    ("Do not compete on", "Payments, UPI rails, reminders, nudges, rewards, or social pressure.", "#FFF8F7", "#A35A1F"),
    ("Compete on", "Clarity, trust, and user-side settlement planning.", "#F7FFFC", "#127A63"),
    ("Positioning", "\"Splitwise helps track and split. Settle Smart helps you close the loop within 7 days when details are messy.\"", "#F7FAFF", "#3A6EA5"),
    ("Validation question", "Is ambiguity/trust (not just payment convenience) a major reason expenses remain unsettled after 7 days?", "#FFFDF3", "#6A5A1F"),
]
cards = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin:8px 0 16px 0;">'
for label, body, bg, color in takeaways:
    cards += f'<div style="background:{bg};border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);"><div style="font-size:10px;font-weight:800;color:{color};text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">{label}</div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">{body}</div></div>'
cards += '</div>'
st.markdown(cards, unsafe_allow_html=True)
