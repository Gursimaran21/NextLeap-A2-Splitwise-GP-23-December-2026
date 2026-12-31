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
st.caption("Competitive landscape in India: how existing products compare and where Settle Smart fits in improving 7-day settlement.")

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
        <b>Note:</b> Market claims are directional (based on 2026 public comparisons, many published by competing apps) - verify on Play Store/App Store before citing in the final deck.
      </div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)


st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">Splitwise (from splitwise.com)</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:12px;">Public product snapshot (competitor/context reference). Sources: <a href="https://www.splitwise.com/" target="_blank" style="color:#127A63;font-weight:700;text-decoration:none;">splitwise.com</a> · <a href="https://www.splitwise.com/about" target="_blank" style="color:#127A63;font-weight:700;text-decoration:none;">about</a> · <a href="https://www.splitwise.com/pro" target="_blank" style="color:#127A63;font-weight:700;text-decoration:none;">pro</a></div>', unsafe_allow_html=True)

st.markdown('''
<div style="display:grid;grid-template-columns:1.2fr 0.8fr;gap:14px;margin:6px 0 14px 0;">
  <div style="background:linear-gradient(135deg,#F2FBF8 0%,#FFFFFF 100%);border:1px solid #D7EFE7;border-radius:20px;padding:22px;box-shadow:0 2px 10px rgba(18,122,99,0.05);">
    <div style="display:inline-block;background:#E8F8F2;color:#127A63;border:1px solid #D7EFE7;border-radius:999px;padding:5px 10px;font-size:10px;font-weight:800;letter-spacing:0.35px;text-transform:uppercase;margin-bottom:12px;">Public product snapshot</div>
    <div style="font-size:28px;line-height:1.2;font-weight:800;color:#127A63;margin-bottom:10px;">Less stress when sharing expenses.</div>
    <div style="color:#2F5E57;font-size:14px;line-height:1.8;margin-bottom:14px;">Splitwise helps people track shared expenses and balances, see who owes who, and settle up across trips, housemates, couples, friends, and family.</div>
    <div style="display:flex;flex-wrap:wrap;gap:8px;">
      <span style="background:#FFFFFF;border:1px solid #D7EFE7;color:#2F5E57;border-radius:999px;padding:6px 10px;font-size:11px;font-weight:700;">iPhone</span>
      <span style="background:#FFFFFF;border:1px solid #D7EFE7;color:#2F5E57;border-radius:999px;padding:6px 10px;font-size:11px;font-weight:700;">Android</span>
      <span style="background:#FFFFFF;border:1px solid #D7EFE7;color:#2F5E57;border-radius:999px;padding:6px 10px;font-size:11px;font-weight:700;">Web</span>
      <span style="background:#FFFFFF;border:1px solid #D7EFE7;color:#2F5E57;border-radius:999px;padding:6px 10px;font-size:11px;font-weight:700;">100+ currencies</span>
      <span style="background:#FFFFFF;border:1px solid #D7EFE7;color:#2F5E57;border-radius:999px;padding:6px 10px;font-size:11px;font-weight:700;">7+ languages</span>
      <span style="background:#FFFFFF;border:1px solid #D7EFE7;color:#2F5E57;border-radius:999px;padding:6px 10px;font-size:11px;font-weight:700;">Free core + Pro</span>
    </div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:20px;padding:18px;box-shadow:0 2px 10px rgba(18,122,99,0.05);">
    <div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:10px;">Simple flow</div>
    <div style="display:grid;gap:10px;">
      <div style="display:flex;gap:10px;align-items:flex-start;"><div style="min-width:26px;height:26px;border-radius:8px;background:#E8F8F2;color:#127A63;font-size:12px;font-weight:800;display:flex;align-items:center;justify-content:center;">1</div><div style="color:#2F5E57;font-size:13px;line-height:1.7;"><b>Add an expense</b> to a group or friend.</div></div>
      <div style="display:flex;gap:10px;align-items:flex-start;"><div style="min-width:26px;height:26px;border-radius:8px;background:#E8F8F2;color:#127A63;font-size:12px;font-weight:800;display:flex;align-items:center;justify-content:center;">2</div><div style="color:#2F5E57;font-size:13px;line-height:1.7;"><b>Splitwise tracks balances</b> and shows who owes who.</div></div>
      <div style="display:flex;gap:10px;align-items:flex-start;"><div style="min-width:26px;height:26px;border-radius:8px;background:#E8F8F2;color:#127A63;font-size:12px;font-weight:800;display:flex;align-items:center;justify-content:center;">3</div><div style="color:#2F5E57;font-size:13px;line-height:1.7;"><b>Settle up / record payment</b> when someone pays back.</div></div>
    </div>
  </div>
</div>

<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin:0 0 14px 0;">
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;"><div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;"><div style="width:28px;height:28px;border-radius:8px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M4 7h16M4 12h16M4 17h10" stroke="#127A63" stroke-width="2" stroke-linecap="round"/></svg></div><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;">What it tracks</div></div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">Shared expenses, running balances, group totals, categories, and who owes who.</div></div>
  <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:16px;padding:16px;"><div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;"><div style="width:28px;height:28px;border-radius:8px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><circle cx="7" cy="7" r="2" stroke="#127A63" stroke-width="2"/><circle cx="17" cy="17" r="2" stroke="#127A63" stroke-width="2"/><path d="M8.5 8.5l7 7M16 7l-4 4M8 17l4-4" stroke="#127A63" stroke-width="2" stroke-linecap="round"/></svg></div><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;">How it splits</div></div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">Equal or unequal splits by amounts, percentages, or shares; supports recurring expenses and simplify debts.</div></div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;"><div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;"><div style="width:28px;height:28px;border-radius:8px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 21s-7-4.4-7-10a4 4 0 0 1 7-2 4 4 0 0 1 7 2c0 5.6-7 10-7 10Z" stroke="#127A63" stroke-width="2" stroke-linejoin="round"/></svg></div><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;">Why people use it</div></div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">Less mental math, less awkwardness, and one shared source of truth for group money.</div></div>
  <div style="background:#EAF9F4;border:1px solid #BFE8D8;border-radius:16px;padding:16px;"><div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;"><div style="width:28px;height:28px;border-radius:8px;background:#DFF6EE;border:1px solid #BFE8D8;display:flex;align-items:center;justify-content:center;"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 3l2.9 5.9 6.1.9-4.4 4.3 1 6.1-5.6-3-5.6 3 1-6.1L3 9.8l6.1-.9L12 3Z" stroke="#127A63" stroke-width="2" stroke-linejoin="round"/></svg></div><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;">Splitwise Pro</div></div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">Receipt scanning, itemization, charts/graphs, search, default splits, currency conversion, ad-free, early access.</div></div>
</div>
''', unsafe_allow_html=True)

st.markdown("""
<div style="margin:6px 0 8px 0;padding:14px 16px;background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
  <div style="display:flex;align-items:center;gap:8px;margin-bottom:6px;"><div style="width:28px;height:28px;border-radius:8px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><circle cx="11" cy="11" r="6" stroke="#127A63" stroke-width="2"/><path d="M16 16l4 4" stroke="#127A63" stroke-width="2" stroke-linecap="round"/></svg></div><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;">Explore details</div></div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.7;">Dig into Splitwise use cases, splitting/settle-up behavior, and Pro/access details (public splitwise.com context).</div>
</div>
""", unsafe_allow_html=True)
sw_tabs = st.tabs(["👥 Groups & use cases", "🧮 Splitting & settle-up", "⭐ Pro & access", "✅ Strengths & limits", "🎯 Relevant to Settle Smart", "📌 India context", "🔗 Sources & notes", "🧾 Real-world scenarios", "❓ Quick FAQ", "🧭 PM takeaways"])
with sw_tabs[0]:
    st.markdown('''<div style="display:flex;align-items:center;gap:10px;margin:6px 0 10px 0;"><div style='width:30px;height:30px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;'><svg width="15" height="15" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M16 11a3 3 0 1 0-2.999-3A3 3 0 0 0 16 11ZM8 11a3 3 0 1 0-3-3 3 3 0 0 0 3 3Zm0 2c-2.67 0-8 1.34-8 4v2h10v-2c0-.7.18-1.37.5-2-.77-.66-1.87-1.2-3.19-1.56A13.7 13.7 0 0 0 8 13Zm8 0c-.77 0-1.66.08-2.58.22 1.32.36 2.42.9 3.19 1.56.32.63.5 1.3.5 2v2h6v-2c0-2.66-5.33-4-8-4Z" fill="#127A63"/></svg></div><div><div style="font-weight:800;color:#127A63;font-size:14px;line-height:1.2;">Where Splitwise fits</div><div style="color:#5F7C76;font-size:11.5px;line-height:1.5;">Public/context snapshot</div></div></div><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:0 0 8px 0;">
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Trips & travel groups</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Track shared trip costs over time so balances stay clear while the group is on the go.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Housemates & recurring bills</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Useful for rent, utilities, groceries, and repeat shared household expenses.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Couples, friends & family</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Supports ongoing shared spending where both people want visibility into who paid what.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Groups + friends structure</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Organize expenses by group and keep friend balances visible across shared activities.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Everyday shared moments</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Covers day-to-day cases like dinners, rides, groceries, and small group purchases that add up over time.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Less awkward money tracking</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">A shared ledger reduces guesswork and keeps everyone aligned on the same balances.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">One place for shared history</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Keeps expense records in one shared view so people can revisit what was added and why a balance exists.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">One-off and ongoing groups</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Fits both short trips/events and long-running groups where shared costs repeat over time.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Visibility before settlement</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Makes pending balances visible before people pay back, so the group has a common reference point.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Cross-device coordination</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Supports group coordination across web and mobile so different members can check or update the same shared record.</div></div>
    </div>''', unsafe_allow_html=True)
with sw_tabs[1]:
    st.markdown('''<div style="display:flex;align-items:center;gap:10px;margin:6px 0 10px 0;"><div style='width:30px;height:30px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;'><svg width="15" height="15" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M7 7h10v2H7V7Zm0 4h10v2H7v-2Zm0 4h6v2H7v-2Z" fill="#127A63"/><path d="M5 4h14v16H5z" stroke="#127A63" stroke-width="2"/></svg></div><div><div style="font-weight:800;color:#127A63;font-size:14px;line-height:1.2;">How splitting and settle-up work</div><div style="color:#5F7C76;font-size:11.5px;line-height:1.5;">Public/context snapshot</div></div></div><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:0 0 8px 0;">
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Flexible split options</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Split equally or unequally (amounts, percentages, shares) depending on the expense.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Balances & simplify debts</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Shows running totals and can simplify debts to reduce the number of repayments.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Recurring expenses & totals</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Supports recurring expenses, categories, and spending totals for ongoing tracking.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Settle up / record payment</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Users can record when someone pays back (cash/online) so balances are up to date.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Categories & spending visibility</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Expense categories and totals help groups understand where shared money is going.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Suggested repayments</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Balance views make it easier to see the next repayment that can settle things up.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Editable expense records</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Expense details can be updated when the amount, payer, or participants were entered incorrectly.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Person-to-person balance clarity</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Shows who owes whom within the group so members can understand the balance before settling up.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Recorded payment history</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Recorded settle-ups help explain why a balance changed and what remains pending.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Handles ongoing expense streams</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Useful when new shared costs keep getting added before older balances are fully settled.</div></div>
    </div>''', unsafe_allow_html=True)
with sw_tabs[2]:
    st.markdown('''<div style="display:flex;align-items:center;gap:10px;margin:6px 0 10px 0;"><div style='width:30px;height:30px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;'><svg width="15" height="15" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 3l2.9 5.9 6.1.9-4.4 4.3 1 6.1-5.6-3-5.6 3 1-6.1L3 9.8l6.1-.9L12 3Z" stroke="#127A63" stroke-width="2" stroke-linejoin="round"/></svg></div><div><div style="font-weight:800;color:#127A63;font-size:14px;line-height:1.2;">Plans, platforms, and access</div><div style="color:#5F7C76;font-size:11.5px;line-height:1.5;">Public/context snapshot</div></div></div><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:0 0 8px 0;">
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Splitwise Pro</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Receipt scanning, itemization, charts/graphs, expense search, default splits, currency conversion, ad-free, and early access.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Platforms</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Available on iPhone, Android, and web for cross-device group use.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Global-ready basics</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Supports 100+ currencies, 7+ languages, offline mode, and cloud sync (per public feature list).</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Public source</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Summary based on public Splitwise pages: <a href="https://www.splitwise.com/" target="_blank" style="color:#127A63;font-weight:700;text-decoration:none;">splitwise.com</a>, <a href="https://www.splitwise.com/about" target="_blank" style="color:#127A63;font-weight:700;text-decoration:none;">about</a>, <a href="https://www.splitwise.com/pro" target="_blank" style="color:#127A63;font-weight:700;text-decoration:none;">pro</a>.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Why Pro can help</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Reduces manual effort for receipt-heavy or detailed expenses (scan/itemize/search/convert) while keeping the same shared ledger.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Free core, paid upgrades</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Core tracking/splitting is available for free, with Pro adding convenience and power-user features.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">On-the-go and desktop-friendly access</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Mobile and web access make it easy to add expenses in the moment or review balances later.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Shared visibility across members</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Each group member can view the same shared balances and expense history from their own device.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Pro for receipt-heavy scenarios</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Receipt scan/itemization and search are especially useful for restaurants, groceries, and travel bills.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Verify latest plan details on source</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Features and plan availability can change; check the official Splitwise pages for the latest details.</div></div>
    </div>''', unsafe_allow_html=True)
with sw_tabs[3]:
    st.markdown('''<div style="display:flex;align-items:center;gap:10px;margin:6px 0 10px 0;"><div style='width:30px;height:30px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;'><svg width="15" height="15" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M9 12l2 2 4-5" stroke="#127A63" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M12 21c4.97 0 9-4.03 9-9s-4.03-9-9-9-9 4.03-9 9 4.03 9 9 9Z" stroke="#127A63" stroke-width="2"/></svg></div><div><div style="font-weight:800;color:#127A63;font-size:14px;line-height:1.2;">What works well and where gaps remain</div><div style="color:#5F7C76;font-size:11.5px;line-height:1.5;">Public/context snapshot</div></div></div><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:0 0 8px 0;">
      <div style="background:#F7FFFC;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Strength: shared clarity</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Clear running balances and a shared ledger make group expenses easier to understand.</div></div>
      <div style="background:#F7FFFC;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Strength: flexible splits</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Handles common real-world cases beyond equal splits (shares/percent/unequal/recurring).</div></div>
      <div style="background:#FFF8F2;border:1px solid #F3DFC9;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#A35A1F;font-size:13px;margin-bottom:6px;">Limit: payment happens outside</div><div style="color:#6A4A2F;font-size:12.5px;line-height:1.7;">Splitwise tracks and records settle-up, but users still complete payment in their own payment flow.</div></div>
      <div style="background:#FFF8F2;border:1px solid #F3DFC9;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#A35A1F;font-size:13px;margin-bottom:6px;">Limit: messy real-world inputs</div><div style="color:#6A4A2F;font-size:12.5px;line-height:1.7;">When details are unclear, users may still need manual interpretation before they feel confident settling.</div></div>
      <div style="background:#F7FFFC;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Strength: simple shared record</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">A common expense ledger gives everyone the same reference point for what was added and who owes what.</div></div>
      <div style="background:#FFF8F2;border:1px solid #F3DFC9;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#A35A1F;font-size:13px;margin-bottom:6px;">Limit: record can drift from reality</div><div style="color:#6A4A2F;font-size:12.5px;line-height:1.7;">If outside payments or edits are not recorded, the app balance can stop matching what actually happened.</div></div>
      <div style="background:#F7FFFC;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Strength: works across common scenarios</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Useful for trips, housemates, couples, and small day-to-day group expenses in one familiar flow.</div></div>
      <div style="background:#FFF8F2;border:1px solid #F3DFC9;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#A35A1F;font-size:13px;margin-bottom:6px;">Limit: social follow-up is still manual</div><div style="color:#6A4A2F;font-size:12.5px;line-height:1.7;">Even with a clear balance, users may delay because checking or asking others can feel awkward.</div></div>
      <div style="background:#F7FFFC;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Strength: cross-platform accessibility</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Web and mobile access makes it easier for different group members to stay on the same page.</div></div>
      <div style="background:#FFF8F2;border:1px solid #F3DFC9;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#A35A1F;font-size:13px;margin-bottom:6px;">Limit: no guarantee of timely closure</div><div style="color:#6A4A2F;font-size:12.5px;line-height:1.7;">An expense can remain unresolved if members don’t review, confirm, or record the final settlement in time.</div></div>
    </div>''', unsafe_allow_html=True)
with sw_tabs[4]:
    st.markdown('''<div style="display:flex;align-items:center;gap:10px;margin:6px 0 10px 0;"><div style='width:30px;height:30px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;'><svg width="15" height="15" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 2v4M12 18v4M4.9 4.9l2.8 2.8M16.3 16.3l2.8 2.8M2 12h4M18 12h4M4.9 19.1l2.8-2.8M16.3 7.7l2.8-2.8" stroke="#127A63" stroke-width="2" stroke-linecap="round"/><circle cx="12" cy="12" r="3" stroke="#127A63" stroke-width="2"/></svg></div><div><div style="font-weight:800;color:#127A63;font-size:14px;line-height:1.2;">Why this matters for the 7-day settlement problem</div><div style="color:#5F7C76;font-size:11.5px;line-height:1.5;">Public/context snapshot</div></div></div><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:0 0 8px 0;">
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">What Splitwise already solves well</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Tracking, splitting, balances, and shared group visibility.</div></div>
      <div style="background:#FFFDF3;border:1px solid #EFE7C8;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#6A5A1F;font-size:13px;margin-bottom:6px;">Gap Settle Smart explores</div><div style="color:#5A4F1F;font-size:12.5px;line-height:1.7;">The user-side clarity/trust gap when an expense is still not fully settled within 7 days.</div></div>
      <div style="background:#F7FFFC;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Settle Smart role</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">A constraint-safe layer for explaining messy inputs, flagging ambiguity, and suggesting a personal next action.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Not in scope</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">No reminders/nudges, no incentives, no payment/UPI changes, no auto-sending messages.</div></div>
      <div style="background:#F7FFFC;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Complements Splitwise</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Settle Smart sits on top of the existing tracking flow; it does not replace Splitwise or payment apps.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Focus on the user's next action</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">The goal is to help the user know what to check or do next to move an expense toward closure.</div></div>
      <div style="background:#F7FFFC;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Early clarity before Day 7</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Surfaces confusion early so small issues don’t become stale, awkward balances after the 7-day window.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Uses only user-provided input</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Works from details the user enters, with no access to contacts, messages, bank, or UPI data.</div></div>
      <div style="background:#F7FFFC;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">AI explains, user decides</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">AI structures the case and flags ambiguity, but the user confirms facts and chooses the final action.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Built for trust and closure</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">The experience is designed to reduce uncertainty and make “settled” feel clear, not assumed.</div></div>
    </div>''', unsafe_allow_html=True)
with sw_tabs[5]:
    st.markdown('''<div style="display:flex;align-items:center;gap:10px;margin:6px 0 10px 0;"><div style='width:30px;height:30px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;'><svg width="15" height="15" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 21s7-5.4 7-11a7 7 0 1 0-14 0c0 5.6 7 11 7 11Z" stroke="#127A63" stroke-width="2"/><circle cx="12" cy="10" r="2.5" stroke="#127A63" stroke-width="2"/></svg></div><div><div style="font-weight:800;color:#127A63;font-size:14px;line-height:1.2;">India usage context</div><div style="color:#5F7C76;font-size:11.5px;line-height:1.5;">Public/context snapshot</div></div></div><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:0 0 8px 0;">
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Common India use cases</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Flatmates, trips, office lunches, and friend groups where expenses are frequent and shared.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">UPI is the settlement rail</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">People often pay via UPI/cash outside Splitwise, then record settlement in the app (product-behavior context).</div></div>
      <div style="background:#FFFDF3;border:1px solid #EFE7C8;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#6A5A1F;font-size:13px;margin-bottom:6px;">Where friction shows up</div><div style="color:#5A4F1F;font-size:12.5px;line-height:1.7;">Small missed entries, unclear splits, and “paid but not recorded” moments can delay closure.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Settle Smart lens</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Settle Smart focuses on the 7-day clarity/trust gap, not on changing payment rails.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Mixed payment habits</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">The same group may use UPI, cash, and bank transfer across different expenses, which makes reconciliation harder.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">High-frequency small expenses</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Food, cabs, tea/snacks, and daily shared costs create many small balances that are easy to lose track of.</div></div>
      <div style="background:#FFFDF3;border:1px solid #EFE7C8;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#6A5A1F;font-size:13px;margin-bottom:6px;">Context lives in chats</div><div style="color:#5A4F1F;font-size:12.5px;line-height:1.7;">Expense details and payment confirmations are often scattered across WhatsApp chats, not in one shared record.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Partial and delayed settlements</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">People may pay in parts or settle later, leaving a period where the real status is unclear.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Common group settings</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Flat shares, weekend trips, office lunches, and friend circles create repeated shared-expense moments.</div></div>
      <div style="background:#FFFDF3;border:1px solid #EFE7C8;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#6A5A1F;font-size:13px;margin-bottom:6px;">Closure needs clarity</div><div style="color:#5A4F1F;font-size:12.5px;line-height:1.7;">In India workflows, payment may happen quickly, but closure still needs a clear record everyone trusts.</div></div>
    </div>''', unsafe_allow_html=True)
with sw_tabs[6]:
    st.markdown('''<div style="display:flex;align-items:center;gap:10px;margin:6px 0 10px 0;"><div style='width:30px;height:30px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;'><svg width="15" height="15" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M10 13a5 5 0 0 0 7.1 0l2.8-2.8a5 5 0 0 0-7.1-7.1L11.2 4.7" stroke="#127A63" stroke-width="2" stroke-linecap="round"/><path d="M14 11a5 5 0 0 0-7.1 0l-2.8 2.8a5 5 0 1 0 7.1 7.1l1.6-1.6" stroke="#127A63" stroke-width="2" stroke-linecap="round"/></svg></div><div><div style="font-weight:800;color:#127A63;font-size:14px;line-height:1.2;">Sources and evidence notes</div><div style="color:#5F7C76;font-size:11.5px;line-height:1.5;">Public/context snapshot</div></div></div><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:0 0 8px 0;">
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Public sources used</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;"><a href="https://www.splitwise.com/" target="_blank" style="color:#127A63;font-weight:700;text-decoration:none;">splitwise.com</a><br><a href="https://www.splitwise.com/about" target="_blank" style="color:#127A63;font-weight:700;text-decoration:none;">splitwise.com/about</a><br><a href="https://www.splitwise.com/pro" target="_blank" style="color:#127A63;font-weight:700;text-decoration:none;">splitwise.com/pro</a></div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">How to read this section</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">This is a competitor/context snapshot for the project, not a full product spec or market-size claim.</div></div>
      <div style="background:#FFFDF3;border:1px solid #EFE7C8;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#6A5A1F;font-size:13px;margin-bottom:6px;">What to verify before final deck</div><div style="color:#5A4F1F;font-size:12.5px;line-height:1.7;">Current plan limits, feature availability by platform/region, and any pricing/pro wording shown on Splitwise pages.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Evidence boundary</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">No logged-in scraping or app scraping; only public pages and user-provided inputs were intended for this project.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Public-page evidence only</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">This section relies on publicly accessible Splitwise pages, not private accounts or internal app data.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">No private user data</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Examples should use anonymized/role-labeled inputs; no personal payment details or real group identities.</div></div>
      <div style="background:#FFFDF3;border:1px solid #EFE7C8;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#6A5A1F;font-size:13px;margin-bottom:6px;">Claims should map to sources</div><div style="color:#5A4F1F;font-size:12.5px;line-height:1.7;">Product/feature statements should be traceable to an official public page before final submission.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Wording/features can change</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Public product copy, plan names, and feature availability may change over time, so verify before the deck.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Visuals are illustrative</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Screenshots/wireframes are used to explain flows and context; they are not claims of live product behavior.</div></div>
      <div style="background:#FFFDF3;border:1px solid #EFE7C8;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#6A5A1F;font-size:13px;margin-bottom:6px;">Context, not endorsement</div><div style="color:#5A4F1F;font-size:12.5px;line-height:1.7;">Competitor mentions are included for landscape understanding, not as endorsements or complete comparisons.</div></div>
    </div>''', unsafe_allow_html=True)
with sw_tabs[7]:
    st.markdown('''<div style="display:flex;align-items:center;gap:10px;margin:6px 0 10px 0;"><div style='width:30px;height:30px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;'><svg width="15" height="15" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M4 6h16M4 12h16M4 18h10" stroke="#127A63" stroke-width="2" stroke-linecap="round"/><path d="M18 17l2 2 3-4" stroke="#127A63" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div><div style="font-weight:800;color:#127A63;font-size:14px;line-height:1.2;">Real-world scenarios</div><div style="color:#5F7C76;font-size:11.5px;line-height:1.5;">Public/context snapshot</div></div></div><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:0 0 8px 0;">
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Weekend trip</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Multiple people pay for cabs, food, and tickets; Splitwise keeps one running balance for the group.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Flatmates</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Rent, utilities, and groceries can be tracked as recurring/shared expenses with clear balances.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Dinner with friends</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">One person pays the bill, adds it, splits it, and others can settle up later.</div></div>
      <div style="background:#FFFDF3;border:1px solid #EFE7C8;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#6A5A1F;font-size:13px;margin-bottom:6px;">Where it can still stall</div><div style="color:#5A4F1F;font-size:12.5px;line-height:1.7;">Even with a clear balance, people may delay if the split feels unclear or they’re unsure what to do next.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Office lunch or team snacks</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">One person pays quickly, adds the bill later, and the group needs to confirm who was included.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Cab ride after an event</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">A ride is split among people going to different stops, making equal split vs custom split unclear.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Shared groceries run</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Roommates buy common items and personal items in one bill, so the split needs a quick check.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Tickets booked by one friend</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">One person books movie/concert tickets for everyone and others settle after confirming the final amount.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Trip advance paid upfront</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">A large advance (hotel/vehicle) is paid by one person and recovered in parts as plans change.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Shared utilities/subscriptions</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Recurring monthly charges are easy to track, but missed months or late payments can create confusion.</div></div>
    </div>''', unsafe_allow_html=True)
with sw_tabs[8]:
    st.markdown('''<div style="display:flex;align-items:center;gap:10px;margin:6px 0 10px 0;"><div style='width:30px;height:30px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;'><svg width="15" height="15" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M9 9a3 3 0 1 1 5.2 2c-.9.9-2.2 1.5-2.2 3" stroke="#127A63" stroke-width="2" stroke-linecap="round"/><circle cx="12" cy="17" r="1" fill="#127A63"/><circle cx="12" cy="12" r="9" stroke="#127A63" stroke-width="2"/></svg></div><div><div style="font-weight:800;color:#127A63;font-size:14px;line-height:1.2;">Quick FAQ</div><div style="color:#5F7C76;font-size:11.5px;line-height:1.5;">Public/context snapshot</div></div></div><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:0 0 8px 0;">
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Is Splitwise a payment app?</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">It tracks shared expenses and balances; users can record settle-up after paying through their own method.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Who is it for?</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Housemates, trips, couples, friends, and family groups sharing expenses.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">What does Pro add?</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Convenience features like receipt scanning, itemization, charts/graphs, search, and currency conversion (per public Pro page).</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Why include this on a competitors page?</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">It sets the baseline Splitwise experience before comparing alternatives and the 7-day settlement gap.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Does Splitwise move money?</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Splitwise is primarily for tracking and balancing shared expenses; actual payments happen outside in the user’s chosen method.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Can I use it on web and mobile?</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Yes - Splitwise is available on web, iPhone, and Android (per public pages), which helps groups stay in sync.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Does it support uneven splits?</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Yes. Public feature messaging highlights equal/unequal splits, including percentages/shares and other split options.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">What if someone paid outside the app?</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">They can record the payment/settle-up in Splitwise so the balance reflects what happened in real life.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Is Pro required to use Splitwise?</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">No. The core experience is free; Pro adds convenience features for heavier or more detailed use cases.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Is this section based on public info?</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Yes. This snapshot is based on public Splitwise pages and project-context framing, not logged-in app scraping.</div></div>
    </div>''', unsafe_allow_html=True)
with sw_tabs[9]:
    st.markdown('''<div style="display:flex;align-items:center;gap:10px;margin:6px 0 10px 0;"><div style='width:30px;height:30px;border-radius:10px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;'><svg width="15" height="15" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M4 20h16M7 16V9m5 7V5m5 11v-7" stroke="#127A63" stroke-width="2" stroke-linecap="round"/></svg></div><div><div style="font-weight:800;color:#127A63;font-size:14px;line-height:1.2;">PM takeaways</div><div style="color:#5F7C76;font-size:11.5px;line-height:1.5;">Public/context snapshot</div></div></div><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:0 0 8px 0;">
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Core wedge</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Splitwise owns the shared ledger: tracking, splitting, and balance visibility across groups.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">User expectation</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Users expect clarity on “who owes who” and an easy way to keep records updated.</div></div>
      <div style="background:#FFFDF3;border:1px solid #EFE7C8;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#6A5A1F;font-size:13px;margin-bottom:6px;">Opportunity space</div><div style="color:#5A4F1F;font-size:12.5px;line-height:1.7;">When inputs are messy or confidence is low, users may still delay settlement beyond 7 days.</div></div>
      <div style="background:#F7FFFC;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Design implication</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">A user-side clarity layer can complement Splitwise without changing payments or nudging others.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Protect trust, not just tracking</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Users settle faster when they trust the numbers, the split, and the record status.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Make the next step obvious</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">A clear user-only next action reduces delay more than a vague balance reminder.</div></div>
      <div style="background:#FFFDF3;border:1px solid #EFE7C8;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#6A5A1F;font-size:13px;margin-bottom:6px;">Measure closure, not just activity</div><div style="color:#5A4F1F;font-size:12.5px;line-height:1.7;">The key outcome is expenses fully settled within 7 days, not just expenses added.</div></div>
      <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Design for messy real inputs</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Real cases include partial payments, missing context, and edits - the UX must handle ambiguity gracefully.</div></div>
      <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Stay within hard constraints</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">The solution must avoid money movement, nudges, incentives, and contacting others on the user’s behalf.</div></div>
      <div style="background:#F7FFFC;border:1px solid #D7EFE7;border-radius:14px;padding:14px;"><div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Complement the core product</div><div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">The best wedge is a clarity layer that improves settlement confidence while Splitwise remains the ledger.</div></div>
    </div>''', unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">Market Snapshot (Splitwise)</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:12px;">Directional, public-context snapshot for the project (not a market-sizing claim).</div>', unsafe_allow_html=True)

st.markdown('''
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px;margin:6px 0 14px 0;">
  <div style="background:linear-gradient(135deg,#F2FBF8,#FFFFFF);border:1px solid #D7EFE7;border-radius:18px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="font-size:11px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">Category</div>
    <div style="color:#127A63;font-size:20px;font-weight:800;line-height:1.2;margin-bottom:6px;">Shared-expense tracking</div>
    <div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Bill splitting + balance visibility for groups.</div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:18px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="font-size:11px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">Core users</div>
    <div style="color:#127A63;font-size:20px;font-weight:800;line-height:1.2;margin-bottom:6px;">Groups & households</div>
    <div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Trips, flatmates, couples, friends, family.</div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:18px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="font-size:11px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">Business model</div>
    <div style="color:#127A63;font-size:20px;font-weight:800;line-height:1.2;margin-bottom:6px;">Freemium</div>
    <div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Free core product + Splitwise Pro upgrades.</div>
  </div>
  <div style="background:#FFFDF3;border:1px solid #EFE7C8;border-radius:18px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="font-size:11px;font-weight:800;color:#6A5A1F;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">India signal</div>
    <div style="color:#6A5A1F;font-size:20px;font-weight:800;line-height:1.2;margin-bottom:6px;">UPI changes the game</div>
    <div style="color:#5A4F1F;font-size:12.5px;line-height:1.7;">Settlement often happens outside the tracker.</div>
  </div>
</div>

<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin:0 0 14px 0;">
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;"><div style="width:28px;height:28px;border-radius:8px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M4 7h16M4 12h16M4 17h10" stroke="#127A63" stroke-width="2" stroke-linecap="round"/></svg></div><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;">Core user jobs</div></div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;">Log shared expenses, split fairly, track balances, reduce awkwardness, and settle up with confidence.</div>
  </div>
  <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;"><div style="width:28px;height:28px;border-radius:8px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M3 12h18M12 3v18" stroke="#127A63" stroke-width="2" stroke-linecap="round"/></svg></div><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;">Platforms & reach</div></div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;">Web, Android, and iOS. Public product messaging also highlights multi-currency/language support for global groups.</div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;"><div style="width:28px;height:28px;border-radius:8px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 3v18M7 7c0-1.7 2.2-3 5-3s5 1.3 5 3-2.2 3-5 3-5 1.3-5 3 2.2 3 5 3 5-1.3 5-3" stroke="#127A63" stroke-width="2" stroke-linecap="round"/></svg></div><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;">How Splitwise makes money</div></div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;">Freemium model: core splitting stays free; Pro adds power features like receipt scanning, itemization, charts, and search.</div>
  </div>
</div>

<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin:0 0 14px 0;">
  <div style="background:#FFFDF3;border:1px solid #EFE7C8;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="font-size:11px;font-weight:800;color:#6A5A1F;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">India context</div>
    <div style="color:#5A4F1F;font-size:13px;line-height:1.75;">Common in flatmate/trip/friend groups. Actual settlement often happens via UPI/cash outside the app, then gets recorded in Splitwise.</div>
  </div>
  <div style="background:#F7FAFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">Competitive pressure</div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;">Competition is shifting from “who can split bills” to “who reduces settlement friction” - especially in UPI-heavy India.</div>
  </div>
  <div style="background:#F7FFFC;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">Opportunity signal for this project</div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;">A gap remains around <b>clarity + trust + user-side next action</b> when an expense is still not fully settled within 7 days.</div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:6px;">Scale / market-share note (directional)</div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;">Exact India market-share/size numbers are not claimed here. Use public signals + primary research before any sizing statement in the final deck.</div>
  </div>
</div>
''', unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">Competitive Landscape (Splitwise)</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:12px;">Who Splitwise competes with in practice - from direct split apps to payment apps and informal workarounds.</div>', unsafe_allow_html=True)

st.markdown('''
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:12px;margin:6px 0 14px 0;">
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:18px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:8px;"><div style="font-weight:800;color:#127A63;font-size:14px;">1. Global split apps</div><span style="font-size:10px;font-weight:800;color:#3A6EA5;background:#F7FAFF;border:1px solid #D7EFE7;border-radius:999px;padding:4px 8px;">Direct</span></div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;margin-bottom:8px;">Tricount, Settle Up, Splid, Kittysplit, Splitser etc.</div>
    <div style="color:#5F7C76;font-size:12px;line-height:1.7;"><b>Compete on:</b> simplicity, travel use, low-friction sharing, no-signup/group-link flows.</div>
  </div>
  <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:18px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:8px;"><div style="font-weight:800;color:#127A63;font-size:14px;">2. India-first split apps</div><span style="font-size:10px;font-weight:800;color:#127A63;background:#E8F8F2;border:1px solid #D7EFE7;border-radius:999px;padding:4px 8px;">Local</span></div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;margin-bottom:8px;">Splitkaro, goDutch, The Hisaab and similar apps.</div>
    <div style="color:#5F7C76;font-size:12px;line-height:1.7;"><b>Compete on:</b> INR/UPI familiarity, free positioning, local UX/language, quick settlement recording.</div>
  </div>
  <div style="background:#FFFDF3;border:1px solid #EFE7C8;border-radius:18px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:8px;"><div style="font-weight:800;color:#6A5A1F;font-size:14px;">3. Payment super-apps</div><span style="font-size:10px;font-weight:800;color:#6A5A1F;background:#FFFBEA;border:1px solid #EFE7C8;border-radius:999px;padding:4px 8px;">Embedded</span></div>
    <div style="color:#5A4F1F;font-size:13px;line-height:1.75;margin-bottom:8px;">Google Pay, PhonePe, Paytm split features.</div>
    <div style="color:#6A5A1F;font-size:12px;line-height:1.7;"><b>Compete on:</b> settlement happening where payment already happens; less app-switching.</div>
  </div>
  <div style="background:#F7FAFF;border:1px solid #D7EFE7;border-radius:18px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:8px;"><div style="font-weight:800;color:#127A63;font-size:14px;">4. Informal workarounds</div><span style="font-size:10px;font-weight:800;color:#5F7C76;background:#FFFFFF;border:1px solid #D7EFE7;border-radius:999px;padding:4px 8px;">Default</span></div>
    <div style="color:#2F5E57;font-size:13px;line-height:1.75;margin-bottom:8px;">WhatsApp chats, UPI screenshots, mental math, cash, spreadsheets.</div>
    <div style="color:#5F7C76;font-size:12px;line-height:1.7;"><b>Compete on:</b> zero setup and familiar habits - “good enough” for many groups.</div>
  </div>
</div>

<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:12px;margin:0 0 14px 0;">
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="font-weight:800;color:#127A63;font-size:14px;margin-bottom:10px;">Where competition actually happens</div>
    <div style="display:grid;gap:8px;">
      <div style="padding:10px 12px;background:#F7FFFC;border:1px solid #E6F3EE;border-radius:10px;color:#2F5E57;font-size:12.5px;line-height:1.7;"><b>Onboarding:</b> who gets a group started fastest.</div>
      <div style="padding:10px 12px;background:#F7FFFC;border:1px solid #E6F3EE;border-radius:10px;color:#2F5E57;font-size:12.5px;line-height:1.7;"><b>Settlement:</b> who makes paying back feel easiest (especially in India/UPI).</div>
      <div style="padding:10px 12px;background:#F7FFFC;border:1px solid #E6F3EE;border-radius:10px;color:#2F5E57;font-size:12.5px;line-height:1.7;"><b>Trust:</b> who makes the split feel clear enough to act on.</div>
      <div style="padding:10px 12px;background:#F7FFFC;border:1px solid #E6F3EE;border-radius:10px;color:#2F5E57;font-size:12.5px;line-height:1.7;"><b>Habit:</b> who becomes the default group ledger over time.</div>
    </div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="font-weight:800;color:#127A63;font-size:14px;margin-bottom:10px;">What this means for Splitwise (India)</div>
    <div style="display:grid;gap:8px;">
      <div style="padding:10px 12px;background:#F7FAFF;border:1px solid #E6EEF5;border-radius:10px;color:#2F5E57;font-size:12.5px;line-height:1.7;">Splitwise competes strongly on <b>expense tracking structure</b> and <b>group history</b>.</div>
      <div style="padding:10px 12px;background:#FFFDF3;border:1px solid #EFE7C8;border-radius:10px;color:#5A4F1F;font-size:12.5px;line-height:1.7;">Payment apps compete strongly on <b>settlement convenience</b>.</div>
      <div style="padding:10px 12px;background:#EAF9F4;border:1px solid #D7EFE7;border-radius:10px;color:#2F5E57;font-size:12.5px;line-height:1.7;">India-first apps compete on <b>local fit + free positioning</b>.</div>
      <div style="padding:10px 12px;background:#FFF8F2;border:1px solid #F3DFC9;border-radius:10px;color:#6A4A2F;font-size:12.5px;line-height:1.7;"><b>Open gap for this project:</b> clarity/trust/user-side closure when an expense is still not fully settled within 7 days.</div>
    </div>
  </div>
</div>
''', unsafe_allow_html=True)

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
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:12px;">Detailed challenger profiles (directional, public-context comparison). These two represent the biggest pressure patterns: low-friction split apps and payment-embedded split flows.</div>', unsafe_allow_html=True)

st.markdown('''
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));gap:12px;margin:6px 0 14px 0;">
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:18px;padding:18px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:12px;">
      <div>
        <div style="font-size:11px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.35px;">Challenger 1</div>
        <div style="font-weight:900;color:#127A63;font-size:24px;line-height:1.2;">Tricount</div>
      </div>
      <div style="font-size:10px;font-weight:800;color:#127A63;background:#E8F8F2;border:1px solid #D7EFE7;border-radius:999px;padding:5px 10px;">Global split app</div>
    </div>
    <div style="margin-bottom:10px;"><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;margin-bottom:4px;">Overview</div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">A group expense-splitting app popular for trips and casual groups. It focuses on quick setup, shared visibility, and low-friction collaboration (including link-based sharing).</div></div>
    <div style="margin-bottom:10px;"><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;margin-bottom:4px;">Target users / use cases</div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">Friends on trips, weekend plans, one-off events, and mixed groups where not everyone wants a heavy setup or long-term app habit.</div></div>
    <div style="margin-bottom:10px;"><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;margin-bottom:4px;">Strengths</div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">• Low onboarding friction (easy group sharing/link-based collaboration)<br>• Good for short-lived groups and travel<br>• Simple expense logging and clear split visibility<br>• Feels lightweight when users just want to “split this trip”</div></div>
    <div style="margin-bottom:10px;"><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;margin-bottom:4px;">Limitations vs Splitwise</div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">• Weaker long-term habit/network in some friend circles<br>• Less “default” for ongoing household ledgers<br>• Not India-UPI-native in the same way as payment apps<br>• May not be the first choice for complex recurring group finance habits</div></div>
    <div style="margin-bottom:10px;"><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;margin-bottom:4px;">Why users choose it over Splitwise</div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">When the group wants speed and minimal setup more than a long-term ledger, Tricount can feel easier to start.</div></div>
    <div style="margin-bottom:10px;"><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;margin-bottom:4px;">Pressure on Splitwise</div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">Competes on convenience and fast group setup, especially for temporary groups and travel.</div></div>
    <div style="background:#FFFDF3;border:1px solid #EFE7C8;border-radius:12px;padding:12px;"><div style="font-size:11px;font-weight:800;color:#6A5A1F;text-transform:uppercase;margin-bottom:4px;">Relevance to 7-day settlement metric</div><div style="color:#5A4F1F;font-size:12.5px;line-height:1.7;">Can reduce setup friction, but does not fully solve ambiguity, trust, missing confirmations, or “who should do what next” - the gaps that can still delay settlement beyond 7 days.</div></div>
  </div>

  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:18px;padding:18px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:12px;">
      <div>
        <div style="font-size:11px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.35px;">Challenger 2</div>
        <div style="font-weight:900;color:#127A63;font-size:24px;line-height:1.2;">Google Pay (Split/Group expenses)</div>
      </div>
      <div style="font-size:10px;font-weight:800;color:#6A5A1F;background:#FFFDF3;border:1px solid #EFE7C8;border-radius:999px;padding:5px 10px;">India/payment challenger</div>
    </div>
    <div style="margin-bottom:10px;"><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;margin-bottom:4px;">Overview</div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">A payment app with embedded split/group expense features, positioned where users already communicate and pay. This makes split + collect/settle feel closer to one flow.</div></div>
    <div style="margin-bottom:10px;"><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;margin-bottom:4px;">Target users / use cases</div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">India UPI users splitting everyday bills, group spends, quick reimbursements, and small social expenses inside an existing payment habit.</div></div>
    <div style="margin-bottom:10px;"><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;margin-bottom:4px;">Strengths</div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">• Payment and split in the same ecosystem<br>• High distribution and daily-use habit in India<br>• Lower “app switching” friction for settlement<br>• Strong fit for quick collect/pay-back moments</div></div>
    <div style="margin-bottom:10px;"><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;margin-bottom:4px;">Limitations vs Splitwise</div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">• Split tracking may feel secondary to payments<br>• Less rich cross-context expense ledger experience<br>• Group history/expense organization depth can be weaker for complex cases<br>• Not optimized as a long-term shared-ledger system for every group type</div></div>
    <div style="margin-bottom:10px;"><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;margin-bottom:4px;">Why users choose it over Splitwise</div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">When the main goal is to collect/pay quickly through UPI, users may prefer the app where money already moves.</div></div>
    <div style="margin-bottom:10px;"><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;margin-bottom:4px;">Pressure on Splitwise</div><div style="color:#2F5E57;font-size:13px;line-height:1.75;">Competes on UPI-native convenience: users can request/settle closer to the moment of payment.</div></div>
    <div style="background:#FFFDF3;border:1px solid #EFE7C8;border-radius:12px;padding:12px;"><div style="font-size:11px;font-weight:800;color:#6A5A1F;text-transform:uppercase;margin-bottom:4px;">Relevance to 7-day settlement metric</div><div style="color:#5A4F1F;font-size:12.5px;line-height:1.7;">Improves payment convenience, but still may not resolve unclear splits, missing confirmations, or “already paid but not recorded” confusion - which can keep expenses unresolved in practice.</div></div>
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
    ("Niptao", "Indian settlement/hisaab app (example)", "Focus on settling/closing dues in local context.", "Competes near the closure/settlement-clarity moment relevant to Settle Smart."),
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
    ("UPI history as the ‘record’", "People rely on UPI app transaction history and screenshots instead of a shared expense ledger.", "Shows payment happened, but not the split logic or who still owes what.", "#FFFDF3"),
    ("Verbal agreement / memory-based tracking", "Friends agree in chat or in person and assume everyone remembers the final balance.", "Breaks down when plans change, amounts are edited, or settlements are partial.", "#FFF8F7"),
    ("Bill photo in chat, split later", "Someone drops the bill photo/total in the group and the split is discussed informally.", "Context gets buried in chat; no single source of truth for final amounts.", "#F7FAFF"),
    ("One person fronts, settles later", "A single person pays for convenience and expects others to settle afterward.", "Creates pending dues and social friction when follow-up is delayed or forgotten.", "#F7FFFC"),
    ("Partial payments with no clear ledger", "People send partial amounts over time (cash/UPI) without updating a shared record.", "Makes it hard to know what is actually settled vs. still pending.", "#FFFDF3"),
    ("Different apps for chat and payment", "The split is discussed in one place and paid in another, with no connected record.", "Context fragmentation increases confusion and delays closure.", "#FFF8F7"),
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
    ("Money movement", "<b>Does not move money</b> - user pays in their own UPI/bank app", "Many provide UPI deep-links or collect inside the payment app"),
    ("Free tier", "Capped free plan; Pro for ads/OCR", "Often free and unlimited"),
    ("Onboarding & group setup", "Strong for ongoing groups; may feel heavier for one-off quick splits", "Often faster for one-off/UPI-first groups (guest links, no-signup, in-app flows)"),
    ("Group history / audit trail", "Strong shared history and balances across time", "Varies; some are lighter and less ledger-oriented"),
    ("Best fit use case", "Recurring groups, trips, flatmates, mixed-platform groups needing a clear ledger", "Quick India UPI settlements, casual one-off splits, local-language/simple flows"),
    ("Trust/clarity for messy cases", "Good structure, but users may still manually interpret messy details", "Usually focused on capture/payment speed, not ambiguity explanation"),
    ("Where our MVP fits", "<b>Not competing on payments</b> (constraint). Competes at the <i>pre-settlement trust & clarity moment</i>: explaining messy input, flagging ambiguity, and giving the current user a personal next action - without nudging others or incentives.", "Mostly compete on settlement convenience / free limits, not trust/clarity/closure support"),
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

st.markdown("<h2 style='color:#1CC29F;margin:10px 0 6px 0;'>Implication for Settle Smart</h2>", unsafe_allow_html=True)
implications = [
    ("Do not compete on payment rails", "Settle Smart should not compete with UPI apps or Splitwise on payments, reminders, nudges, rewards, or social pressure. Its wedge is the <b>pre-settlement clarity moment</b>."),
    ("Focus on messy, low-confidence cases", "The biggest opportunity is when users delay because the split feels unclear or untrusted (missing details, partial payments, edited bills, ‘I thought it was settled’)."),
    ("Make the next step obvious for the user", "Settle Smart should turn messy input into a clear summary, flag ambiguity, show confidence, and give a <b>user-only 7-day action checklist</b>."),
    ("Keep the human in control", "The user reviews and confirms before acting. Any message draft is <b>manual-copy only</b> and never auto-sent; no one else is contacted by the product."),
    ("Measure value by closure confidence", "Success should be judged by whether users feel clear enough to act and whether shared expenses move to fully settled within 7 days (without policy-violating mechanics)."),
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
st.markdown("<div style='color:#5F7C76;font-size:13px;margin-bottom:12px;'>Even with UPI apps and local alternatives, Splitwise keeps a strong “default ledger” position for many groups.</div>", unsafe_allow_html=True)
reasons = [
    ("Familiarity & network effect", "Groups already exist on Splitwise; switching means moving everyone and rebuilding habits.", "High switching cost"),
    ("Cross-platform habit", "Works across iPhone, Android, and web - useful when groups use mixed devices.", "Works for mixed groups"),
    ("Strong split logic", "Handles equal/unequal, shares/percent, and practical edge cases better than chat/manual methods.", "Trust in the math"),
    ("Readable history", "Balances and expense history are easier to audit than chat threads or screenshots.", "Shared source of truth"),
    ("Travel/group use case fit", "Especially useful for trips and recurring shared households where costs accumulate over time.", "Built for ongoing groups"),
    ("Neutral group ledger", "Feels like a shared record rather than one person’s payment app or personal note.", "Less awkward"),
    ("Low mental load", "Running balances reduce repeated calculations and “who owes who” confusion.", "Less manual work"),
    ("Good-enough settle-up workflow", "Even if payment happens outside, recording settlement keeps the ledger clear.", "Closure visibility"),
    ("Works for messy real-life groups", "People join late, expenses change, and different members pay at different times - Splitwise handles this better than ad-hoc chat.", "Real-world flexibility"),
    ("Trust built over time", "Users trust the app because it has stored past group history and settlements across many events/trips.", "History = confidence"),
]
cards = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:12px;margin:8px 0 16px 0;">'
for title, desc, tag in reasons:
    cards += f'''<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
  <div style="display:flex;align-items:flex-start;justify-content:space-between;gap:10px;margin-bottom:8px;">
    <div style="font-weight:800;color:#127A63;font-size:14px;line-height:1.35;">{title}</div>
    <div style="font-size:10px;font-weight:800;color:#127A63;background:#E8F8F2;border:1px solid #D7EFE7;border-radius:999px;padding:4px 8px;white-space:nowrap;">{tag}</div>
  </div>
  <div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">{desc}</div>
</div>'''
cards += '</div>'
st.markdown(cards, unsafe_allow_html=True)

st.markdown("<h2 style='color:#1CC29F;margin:10px 0 6px 0;'>6) Where competitors are stronger (India context)</h2>", unsafe_allow_html=True)
st.markdown("<div style='color:#5F7C76;font-size:13px;margin-bottom:12px;'>In India, alternatives often win on payment proximity, price/free limits, and local convenience - not necessarily on better ledger clarity.</div>", unsafe_allow_html=True)
strengths = [
    ("UPI-native settlement flow", "Payment apps reduce \"track here, pay there\" friction by keeping split + pay closer together.", "Settlement speed", "#FFFDF3"),
    ("Free/unlimited positioning", "Some India-first apps market no caps as a key advantage for frequent users.", "Price/value", "#E8F8F2"),
    ("Low onboarding friction", "Guest links / no-signup flows can work better for one-off groups and quick trips.", "Fast start", "#F7FAFF"),
    ("Local language and India-first UX", "Some competitors emphasize INR, UPI, Hinglish/local context, and familiar flows.", "Local fit", "#F7FFFC"),
    ("Fast capture features", "AI receipt scanning / itemization in free or cheaper tiers (claims vary).", "Capture convenience", "#FFF8F7"),
    ("Payment-app distribution", "UPI apps already have daily habit and reach, so split features show up where users already are.", "Built-in distribution", "#FFFDF3"),
    ("Quick collect/remind-within-payment-context", "Some payment flows make it easier to request money in the same place users pay (note: outside this project's nudge scope).", "Collection convenience", "#F7FAFF"),
    ("Perceived “good enough” for small bills", "For small one-off spends, users may prefer a quick UPI request/chat over maintaining a full ledger.", "Low-effort default", "#F7FFFC"),
    ("Faster perceived closure", "When payment and confirmation happen in the same app flow, users feel “done” sooner even if record-keeping is weaker.", "Closure feeling", "#FFFDF3"),
    ("Local social/group sharing patterns", "India-first apps often optimize for WhatsApp-style sharing, local groups, and quick participant onboarding.", "Sharing fit", "#F7FAFF"),
]
cards = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:12px;margin:8px 0 16px 0;">'
for title, desc, tag, bg in strengths:
    cards += f'''<div style="background:{bg};border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
  <div style="display:flex;align-items:flex-start;justify-content:space-between;gap:10px;margin-bottom:8px;">
    <div style="font-weight:800;color:#127A63;font-size:14px;line-height:1.35;">{title}</div>
    <div style="font-size:10px;font-weight:800;color:#6A5A1F;background:#FFFFFF;border:1px solid #D7EFE7;border-radius:999px;padding:4px 8px;white-space:nowrap;">{tag}</div>
  </div>
  <div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">{desc}</div>
</div>'''
cards += '</div>'
st.markdown(cards, unsafe_allow_html=True)

st.markdown("<h2 style='color:#1CC29F;margin:10px 0 6px 0;'>7) Gaps / opportunity for Settle Smart (within constraints)</h2>", unsafe_allow_html=True)
gaps = [
    ("Messy inputs create confusion", "Users delay action when they do not trust the split.", "Parse messy notes into a structured expense summary."),
    ("Ambiguity is not surfaced clearly", "Unclear cases stay unresolved.", "Flag missing info/assumptions and ask the user to verify."),
    ("No user-side closure plan", "Users know the balance but not the next step.", "Provide a 7-day checklist with user-only actions."),
    ("Settlement status is mentally tracked", "\"I thought it was settled\" persists.", "Case status: needs review / clarified / ready / settled."),
    ("People avoid awkward follow-up", "Delays closure beyond 7 days.", "Manual-copy draft (user sends themselves; no auto-send)."),
    ("Partial payments are hard to track mentally", "Users lose track of what is paid vs pending after multiple small settlements.", "Show a clear paid/pending view and next action based on the current balance (user-confirmed)."),
    ("Context is scattered across apps", "Split details live in chat, UPI history, screenshots, and memory.", "Bring user-provided context into one structured, reviewable summary before action."),
    ("No confidence signal before action", "Users hesitate when they are unsure if the split is correct.", "Show confidence/assumptions so the user can verify before settling."),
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

st.markdown("<h2 style='color:#1CC29F;margin:10px 0 6px 0;'>8) Competitive takeaway for Settle Smart</h2>", unsafe_allow_html=True)
st.markdown("<div style='color:#5F7C76;font-size:13px;margin-bottom:12px;'>Settle Smart should win as a clarity-and-closure layer, not as another payments or reminder product.</div>", unsafe_allow_html=True)
takeaways = [
    ("Do not compete on", "Payments, UPI rails, reminders, nudges, rewards, or social pressure.", "#FFF8F7", "#A35A1F", "Boundary"),
    ("Compete on", "Clarity, trust, and user-side settlement planning for messy real-world splits.", "#F7FFFC", "#127A63", "Wedge"),
    ("Settle Smart's wedge", "Help the current user understand a messy expense, see what's unclear, and choose a safe next action to close it within 7 days.", "#EAF9F4", "#127A63", "Core job"),
    ("Positioning", "\"Splitwise helps track and split. Settle Smart helps you close the loop within 7 days when details are messy.\"", "#F7FAFF", "#3A6EA5", "Message"),
    ("What to prove", "Users delay settlement not just because of payment friction, but because of ambiguity, low confidence, and missing closure steps.", "#FFFDF3", "#6A5A1F", "Hypothesis"),
    ("Product guardrails", "User-confirmed actions only, manual-copy drafts only, no contacting others, no money movement, no sensitive payment/personal data.", "#FFFFFF", "#127A63", "Safety"),
    ("Complement, don't replace", "Settle Smart should complement Splitwise’s ledger by handling the messy pre-settlement moment, not rebuild tracking or payments.", "#F7FFFC", "#127A63", "Strategy"),
    ("Start with the highest-friction cases", "Focus first on unresolved/ambiguous expenses where users feel unsure (partial payments, missing details, unclear splits).", "#FFFDF3", "#6A5A1F", "Focus"),
    ("Success signal", "Users understand the split, trust the next step, and move more shared expenses to fully settled within 7 days.", "#EAF9F4", "#127A63", "Metric"),
    ("What to avoid building", "No feature creep into reminders, auto-messaging, gamification, wallets, or UPI/payment flows.", "#FFF8F7", "#A35A1F", "Avoid"),
    ("Evidence to collect next", "Validate with real user examples: which ambiguity types cause delay, and whether clarity + checklist improves 7-day closure.", "#F7FAFF", "#3A6EA5", "Next proof"),
    ("Decision rule for MVP", "Keep only features that help the user understand, verify, and close their own pending share within 7 days.", "#F7FFFC", "#127A63", "MVP rule"),
]
cards = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:12px;margin:8px 0 16px 0;">'
for label, body, bg, color, tag in takeaways:
    cards += f'''<div style="background:{bg};border:1px solid #D7EFE7;border-radius:18px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);position:relative;overflow:hidden;">
  <div style="position:absolute;top:0;left:0;width:100%;height:4px;background:{color};opacity:0.25;"></div>
  <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:8px;">
    <div style="font-size:10px;font-weight:800;color:{color};text-transform:uppercase;letter-spacing:0.35px;">{label}</div>
    <div style="font-size:10px;font-weight:700;color:#5F7C76;background:#FFFFFF;border:1px solid #E6F3EE;border-radius:999px;padding:3px 8px;white-space:nowrap;">{tag}</div>
  </div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.75;">{body}</div>
</div>'''
cards += '</div>'
st.markdown(cards, unsafe_allow_html=True)
