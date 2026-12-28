import base64
from pathlib import Path

import streamlit as st

_icon = Path(__file__).resolve().parent / "assets" / "splitwise-image-3.jpg"
if _icon.exists():
    _b64 = base64.b64encode(_icon.read_bytes()).decode()
    st.markdown(
        f'''
<div style="display:flex;align-items:center;gap:10px;margin-bottom:0;">
  <img src="data:image/jpeg;base64,{_b64}" alt="Splitwise icon" style="width:56px;height:56px;object-fit:contain;border-radius:8px;" />
  <h1 style="color:#1CC29F;margin:0;">Splitwise</h1>
</div>
''',
        unsafe_allow_html=True,
    )
else:
    st.markdown('<h1 style="color:#1CC29F;">Splitwise</h1>', unsafe_allow_html=True)
st.caption("Splitwise helps people track shared expenses and balances with housemates, trips, groups, friends, and family - making it easier to see who owes who and settle up.")

st.markdown('<h2 style="color:#1CC29F;margin-bottom:4px;">About Splitwise</h2>', unsafe_allow_html=True)
st.markdown(
    '<div style="color:#2F5E57;font-size:15px;line-height:1.7;margin-bottom:14px;">Splitwise is a shared-expense app that helps people split bills, track balances, and settle up with less stress across trips, homes, and everyday groups.</div>',
    unsafe_allow_html=True,
)
_android_dir = Path(__file__).resolve().parent / "assets" / "android_2026" / "Android"
_android_imgs = [
    ("Groups tab", _android_dir / "Android_Groups tab.png"),
    ("Group details", _android_dir / "Android_Group details.png"),
    ("Add expense", _android_dir / "Android_Add expense.png"),
    ("Record payment", _android_dir / "Android_Record payment.png"),
    ("Friends tab", _android_dir / "Android_Friends tab.png"),
]
_img_cols = st.columns(5)
for col, (label, img_path) in zip(_img_cols, _android_imgs):
    with col:
        if img_path.exists():
            st.image(str(img_path), caption=label, use_container_width=True)
about_points = [
    ("What it is", "Splitwise is a Providence, RI-based company that makes it easy to split bills with friends and family.", '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none"><circle cx="12" cy="12" r="8" stroke="#1CC29F" stroke-width="1.8"/><path d="M12 7v5l3 2" stroke="#127A63" stroke-width="1.8" stroke-linecap="round"/></svg>'''),
    ("What it organizes", "Shared expenses and IOUs in one place so everyone can see who they owe.", '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M5 7h14M5 12h14M5 17h9" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round"/></svg>'''),
    ("Everyday use cases", "Sharing a ski vacation, splitting rent with roommates, or paying someone back for lunch.", '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M7 10l5-5 5 5" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round"/><path d="M9 10v7h6v-7" stroke="#127A63" stroke-width="1.8" stroke-linecap="round"/></svg>'''),
    ("Access anywhere", "Data is stored in the cloud and accessible on iPhone, Android, or computer.", '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M8 17h8a4 4 0 0 0 0-8 5 5 0 0 0-9.7 1.5A3.5 3.5 0 0 0 8 17Z" stroke="#1CC29F" stroke-width="1.8"/></svg>'''),
    ("Fairness focus", "Beyond helping people honor debts, Splitwise provides mediation advice about fairness issues through “fairness calculators” (crowdsourced data turned into a neutral fairness opinion).", '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M12 4v16M7 7h10" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round"/><path d="m6 7-2 4h4L6 7Zm12 0-2 4h4l-2-4Z" stroke="#127A63" stroke-width="1.6" stroke-linejoin="round"/></svg>'''),
]
def _about_card(title, desc, icon, min_h):
    return f'''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:{min_h}px;margin-bottom:12px;">
  <div style="width:36px;height:36px;border-radius:10px;background:#E8F8F2;border:1px solid #CFEFE5;display:flex;align-items:center;justify-content:center;margin-bottom:10px;">{icon}</div>
  <div style="font-weight:700;color:#127A63;font-size:15px;margin-bottom:6px;">{title}</div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.7;">{desc}</div>
</div>'''
cols = st.columns(3)
for col, (title, desc, icon) in zip(cols, about_points[:3]):
    with col:
        st.markdown(_about_card(title, desc, icon, 170), unsafe_allow_html=True)
cols2 = st.columns(2)
for col, (title, desc, icon) in zip(cols2, about_points[3:]):
    with col:
        st.markdown(_about_card(title, desc, icon, 150), unsafe_allow_html=True)

st.markdown(
    '''
<div style="background:linear-gradient(135deg,#1CC29F 0%,#17A887 100%);color:#fff;border-radius:16px;padding:18px 20px;margin:0 0 14px 0;">
  <div style="font-size:12px;font-weight:700;letter-spacing:0.04em;opacity:0.95;margin-bottom:6px;">POSITIONING</div>
  <div style="font-size:24px;font-weight:800;line-height:1.3;">Less stress when sharing expenses</div>
  <div style="margin-top:8px;font-size:14px;opacity:0.95;">For housemates, trips, groups, friends, family, and partners.</div>
</div>
''',
    unsafe_allow_html=True,
)

c1, c2 = st.columns(2)
with c1:
    st.markdown(
        '''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:180px;">
  <div style="width:36px;height:36px;border-radius:10px;background:#E8F8F2;border:1px solid #CFEFE5;display:flex;align-items:center;justify-content:center;margin-bottom:10px;">
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M12 3 14.8 8.2 20 9l-4 4 1 6-5-2.8L7 19l1-6-4-4 5.2-.8L12 3Z" stroke="#1CC29F" stroke-width="1.7" stroke-linejoin="round"/></svg>
  </div>
  <div style="font-weight:700;color:#127A63;margin-bottom:8px;">Core value prop</div>
  <div style="color:#2F5E57;font-size:14px;line-height:1.7;">
    Track shared expenses/balances, see who owes who, and settle up.
    <br><br><strong>Platforms:</strong> Free for iPhone, Android, and web.
  </div>
</div>
''',
        unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        '''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:180px;">
  <div style="width:36px;height:36px;border-radius:10px;background:#E8F8F2;border:1px solid #CFEFE5;display:flex;align-items:center;justify-content:center;margin-bottom:10px;">
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M4 12h11" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round"/><path d="m12 8 4 4-4 4" stroke="#127A63" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><path d="M20 7v10" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round"/></svg>
  </div>
  <div style="font-weight:700;color:#127A63;margin-bottom:8px;">How it helps</div>
  <div style="color:#2F5E57;font-size:14px;line-height:1.7;">
    Add expenses quickly before you forget who paid, keep balances updated, and settle up by recording cash or online payments.
  </div>
</div>
''',
        unsafe_allow_html=True,
    )

st.markdown('<div style="height:10px;"></div>', unsafe_allow_html=True)
k1, k2, k3, k4 = st.columns(4)
icons = {
    "Track balances": '''<svg width="22" height="22" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M4 7.5h10a2.5 2.5 0 0 1 0 5H7" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round"/><path d="M8.5 10 6 12.5 8.5 15" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><path d="M20 16.5H10a2.5 2.5 0 0 1 0-5h7" stroke="#127A63" stroke-width="1.8" stroke-linecap="round"/><path d="M15.5 9 18 11.5 15.5 14" stroke="#127A63" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>''',
    "Organize expenses": '''<svg width="22" height="22" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M7 7h10M7 12h10M7 17h6" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round"/><circle cx="4.5" cy="7" r="1" fill="#127A63"/><circle cx="4.5" cy="12" r="1" fill="#127A63"/><circle cx="4.5" cy="17" r="1" fill="#127A63"/></svg>''',
    "Add expenses easily": '''<svg width="22" height="22" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><circle cx="12" cy="12" r="8" stroke="#1CC29F" stroke-width="1.8"/><path d="M12 8v8M8 12h8" stroke="#127A63" stroke-width="1.8" stroke-linecap="round"/></svg>''',
    "Pay friends back": '''<svg width="22" height="22" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M3 7h13a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H3V7Z" stroke="#1CC29F" stroke-width="1.8" stroke-linejoin="round"/><path d="M18 10h1.5A1.5 1.5 0 0 1 21 11.5v1A1.5 1.5 0 0 1 19.5 14H18" stroke="#127A63" stroke-width="1.8"/><circle cx="10" cy="12" r="2" stroke="#127A63" stroke-width="1.8"/></svg>''',
}
for col, title, desc in [
    (k1, "Track balances", "Keep track of shared expenses, balances, and who owes who."),
    (k2, "Organize expenses", "Split expenses with any group (trips, housemates, friends, family)."),
    (k3, "Add expenses easily", "Quickly add expenses on the go before you forget who paid."),
    (k4, "Pay friends back", "Settle up with a friend and record any cash or online payment."),
]:
    with col:
        st.markdown(f'''
<div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;padding:14px;min-height:150px;margin-bottom:12px;">
  <div style="width:38px;height:38px;border-radius:10px;background:#E8F8F2;border:1px solid #CFEFE5;display:flex;align-items:center;justify-content:center;margin-bottom:10px;">{icons[title]}</div>
  <div style="font-weight:700;color:#127A63;margin-bottom:6px;font-size:14px;">{title}</div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.7;">{desc}</div>
</div>''', unsafe_allow_html=True)

f1, f2 = st.columns(2)
with f1:
    st.markdown(
        '''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:230px;">
  <div style="width:36px;height:36px;border-radius:10px;background:#E8F8F2;border:1px solid #CFEFE5;display:flex;align-items:center;justify-content:center;margin-bottom:10px;">
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M5 6h14M5 12h14M5 18h14" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round"/><path d="M9 6v12" stroke="#127A63" stroke-width="1.5" stroke-linecap="round"/></svg>
  </div>
  <div style="font-weight:700;color:#127A63;margin-bottom:8px;">Core features</div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.8;">
    Groups/friends, equal/unequal/%/shares splits, total balances, simplify debts, recurring expenses, offline mode, cloud sync, spending totals, categories, 7+ languages, 100+ currencies, payment integrations.
  </div>
</div>
''',
        unsafe_allow_html=True,
    )
with f2:
    st.markdown(
        '''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:230px;">
  <div style="width:36px;height:36px;border-radius:10px;background:#E8F8F2;border:1px solid #CFEFE5;display:flex;align-items:center;justify-content:center;margin-bottom:10px;">
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="m12 3 2.5 5 5.5.8-4 3.9.9 5.6-4.9-2.6L7.1 18.3 8 12.7 4 8.8 9.5 8 12 3Z" stroke="#1CC29F" stroke-width="1.7" stroke-linejoin="round"/></svg>
  </div>
  <div style="font-weight:700;color:#127A63;margin-bottom:8px;">Splitwise Pro (premium)</div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.8;">
    Receipt scanning, itemization, charts/graphs, currency conversion, expense search, default splits, ad-free experience, and early access to new features.
  </div>
</div>
''',
        unsafe_allow_html=True,
    )

st.markdown('<div style="height:10px;"></div>', unsafe_allow_html=True)
d1, d2, d3 = st.columns(3)
details = [
    (d1, "Common use cases", "Trips, housemates/shared rent & bills, couples/partners, friends, and family groups.", '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2" stroke="#1CC29F" stroke-width="1.8"/><circle cx="9" cy="7" r="3" stroke="#127A63" stroke-width="1.8"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round"/></svg>'''),
    (d2, "Group flexibility", "Supports both one-off and ongoing groups (e.g., trips, recurring household expenses).", '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M4 7h6v6H4V7Zm10 0h6v6h-6V7ZM9 17h6v3H9v-3Z" stroke="#1CC29F" stroke-width="1.8" stroke-linejoin="round"/><path d="M10 10h4M12 13v4" stroke="#127A63" stroke-width="1.6" stroke-linecap="round"/></svg>'''),
    (d3, "Why users value it", "Reduces awkwardness around money, useful for group trips/roommates/loans, and helps manage balances clearly.", '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M12 21s-7-4.4-7-10a4 4 0 0 1 7-2 4 4 0 0 1 7 2c0 5.6-7 10-7 10Z" stroke="#1CC29F" stroke-width="1.8" stroke-linejoin="round"/></svg>'''),
]
for col, title, desc, icon in details:
    with col:
        st.markdown(f'''
<div style="background:#F3FBF8;border:1px solid #D7EFE7;border-radius:14px;padding:14px;min-height:150px;margin-bottom:12px;">
  <div style="width:36px;height:36px;border-radius:10px;background:#FFFFFF;border:1px solid #CFEFE5;display:flex;align-items:center;justify-content:center;margin-bottom:10px;">{icon}</div>
  <div style="font-weight:700;color:#127A63;margin-bottom:6px;font-size:14px;">{title}</div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.7;">{desc}</div>
</div>''', unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 10px 0;">Splitwise Values</h2>', unsafe_allow_html=True)
values = [
    ("Casual, even silly", "vs. formal & hierarchical", "A fun environment supports creativity, individual expression, and humility.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><circle cx="12" cy="12" r="8" stroke="#1CC29F" stroke-width="1.8"/><path d="M8.5 14s1.3 2 3.5 2 3.5-2 3.5-2" stroke="#127A63" stroke-width="1.8" stroke-linecap="round"/><circle cx="9" cy="10" r="1" fill="#127A63"/><circle cx="15" cy="10" r="1" fill="#127A63"/></svg>'''),
    ("Open and inclusive", "vs. exclusive or elite", "Everyone on our team has a voice in the choices we make. We welcome coworkers outside of our pre-existing social and professional networks.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2" stroke="#1CC29F" stroke-width="1.8"/><circle cx="9" cy="7" r="3" stroke="#127A63" stroke-width="1.8"/><path d="M20 8v6M17 11h6" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round"/></svg>'''),
    ("Mission first", "vs. transactional, short-term", "Helping reduce awkward conversations and strengthen relationships is our priority.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><circle cx="12" cy="12" r="8" stroke="#1CC29F" stroke-width="1.8"/><circle cx="12" cy="12" r="3" stroke="#127A63" stroke-width="1.8"/><circle cx="12" cy="12" r="1" fill="#127A63"/></svg>'''),
    ("Practice kindness", "vs. blunt, rude", "A psychologically safe environment helps us do our best work.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M12 21s-7-4.4-7-10a4 4 0 0 1 7-2 4 4 0 0 1 7 2c0 5.6-7 10-7 10Z" stroke="#1CC29F" stroke-width="1.8" stroke-linejoin="round"/></svg>'''),
    ("Address root causes", "vs. assign blame", "Mistakes happen. We focus on building resilient systems to prevent them.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M12 3v3M12 18v3M4.2 7.2l2.1 2.1M17.7 14.7l2.1 2.1M3 12h3M18 12h3M4.2 16.8l2.1-2.1M17.7 9.3l2.1-2.1" stroke="#1CC29F" stroke-width="1.6" stroke-linecap="round"/><circle cx="12" cy="12" r="3" stroke="#127A63" stroke-width="1.8"/></svg>'''),
    ("Science, not sales", "vs. persuasion or pitching", "A factual, neutral point-of-view is the best way to start a conversation.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M9 3h6M10 3v5l-4 7a3 3 0 0 0 2.6 4.5h6.8A3 3 0 0 0 18 15l-4-7V3" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round"/><path d="M8 14h8" stroke="#127A63" stroke-width="1.6"/></svg>'''),
    ("Stay iterative", "vs. get it right the first time", "We learn best by seeing our product in action.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M4 4v5h.6M20 20v-5h-.6" stroke="#127A63" stroke-width="1.8" stroke-linecap="round"/><path d="M20 9a8 8 0 0 0-13.7-4.7L4 9m0 6a8 8 0 0 0 13.7 4.7L20 15" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round"/></svg>'''),
    ("Show, don't tell", "vs. follow orders", "The real values are the ones we show, not aspirational ones.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M2 12s3.5-5 10-5 10 5 10 5-3.5 5-10 5S2 12 2 12Z" stroke="#1CC29F" stroke-width="1.8"/><circle cx="12" cy="12" r="2.5" stroke="#127A63" stroke-width="1.8"/></svg>'''),
]
for i in range(0, len(values), 2):
    cols = st.columns(2)
    for col, (title, vs, desc, icon) in zip(cols, values[i:i+2]):
        with col:
            st.markdown(
                f'''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:160px;margin-bottom:12px;box-shadow:0 1px 2px rgba(0,0,0,0.03);">
  <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:10px;">
    <div style="display:flex;align-items:center;gap:10px;">
      <div style="width:34px;height:34px;border-radius:10px;background:#E8F8F2;border:1px solid #CFEFE5;display:flex;align-items:center;justify-content:center;">{icon}</div>
      <div style="font-weight:700;color:#127A63;font-size:15px;line-height:1.4;">{title}</div>
    </div>
    <div style="background:#FFF1F0;color:#8A1F1F;border:1px solid #F2D7D5;border-radius:999px;padding:3px 8px;font-size:11px;font-weight:600;white-space:nowrap;">{vs}</div>
  </div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.7;">{desc}</div>
</div>
''',
                unsafe_allow_html=True,
            )

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 10px 0;">Splitwise Business</h2>', unsafe_allow_html=True)
biz = [
    ("What it is", "Splitwise is a Providence, RI-based company that makes it easy to split bills with friends and family. It organizes shared expenses and IOUs in one place so everyone can see who they owe."),
    ("Core problem it solves", "Reduces stress and awkwardness around shared money in relationships (trips, roommates, partners, friends, family)."),
    ("Product", "Shared-expense tracking app/web product for adding expenses, tracking balances, splitting costs (equal/unequal/%/shares), simplifying debts, and recording settlements (cash/online payment)."),
    ("Target users / use cases", "Housemates, trips/groups, couples, friends, and family; one-off and recurring shared expenses (rent, travel, meals, etc.)."),
    ("Platforms & access", "iPhone, Android, and web; cloud-synced access across devices."),
    ("Business model (freemium)", "Free core product + Splitwise Pro paid subscription for advanced features."),
    ("Monetization / Pro value", "Unlimited expenses, transaction import (US), currency conversion, charts/graphs, receipt scanning, itemization, expense search, default split settings, early access to new features, and ad-free experience."),
    ("Differentiation / trust angle", "Focus on fairness and relationship-friendly money management (including fairness calculators mentioned on the About page)."),
    ("Mission", "Remove the stress and awkwardness that money places on our most important relationships."),
]
icons = {
    "What it is":"<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><circle cx='12' cy='12' r='8' stroke='#1CC29F' stroke-width='1.8'/><path d='M12 7v5l3 2' stroke='#127A63' stroke-width='1.8' stroke-linecap='round'/></svg>",
    "Core problem it solves":"<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M12 21s-7-4.4-7-10a4 4 0 0 1 7-2 4 4 0 0 1 7 2c0 5.6-7 10-7 10Z' stroke='#1CC29F' stroke-width='1.8'/></svg>",
    "Product":"<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><rect x='3' y='4' width='18' height='16' rx='2' stroke='#1CC29F' stroke-width='1.8'/><path d='M7 8h10M7 12h6' stroke='#127A63' stroke-width='1.8' stroke-linecap='round'/></svg>",
    "Target users / use cases":"<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2' stroke='#1CC29F' stroke-width='1.8'/><circle cx='9' cy='7' r='3' stroke='#127A63' stroke-width='1.8'/></svg>",
    "Platforms & access":"<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><rect x='3' y='4' width='18' height='12' rx='2' stroke='#1CC29F' stroke-width='1.8'/><path d='M8 20h8' stroke='#127A63' stroke-width='1.8' stroke-linecap='round'/></svg>",
    "Business model (freemium)":"<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7H14a3.5 3.5 0 0 1 0 7H6' stroke='#1CC29F' stroke-width='1.8' stroke-linecap='round'/></svg>",
    "Monetization / Pro value":"<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='m12 3 2.5 5 5.5.8-4 3.9.9 5.6-4.9-2.6L7.1 18.3 8 12.7 4 8.8 9.5 8 12 3Z' stroke='#1CC29F' stroke-width='1.7' stroke-linejoin='round'/></svg>",
    "Differentiation / trust angle":"<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M12 3 19 6v5c0 5-3.5 7.5-7 9-3.5-1.5-7-4-7-9V6l7-3Z' stroke='#1CC29F' stroke-width='1.8'/><path d='m9 12 2 2 4-5' stroke='#127A63' stroke-width='1.8' stroke-linecap='round'/></svg>",
    "Mission":"<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><circle cx='12' cy='12' r='8' stroke='#1CC29F' stroke-width='1.8'/><circle cx='12' cy='12' r='3' stroke='#127A63' stroke-width='1.8'/><circle cx='12' cy='12' r='1' fill='#127A63'/></svg>",
}
for i in range(0, len(biz), 3):
    cols = st.columns(3)
    for col, (title, desc) in zip(cols, biz[i:i+3]):
        with col:
            st.markdown(f'''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:170px;margin-bottom:12px;">
  <div style="width:34px;height:34px;border-radius:10px;background:#E8F8F2;border:1px solid #CFEFE5;display:flex;align-items:center;justify-content:center;margin-bottom:10px;">{icons[title]}</div>
  <div style="font-weight:700;color:#127A63;font-size:14px;margin-bottom:6px;">{title}</div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.7;">{desc}</div>
</div>''', unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 10px 0;">Splitwise Services</h2>', unsafe_allow_html=True)
services = [
    ("Shared expense tracking", "Add and track shared expenses for trips, housemates, friends, family, and groups."),
    ("Balance tracking", "Shows who owes who and total balances across people and groups."),
    ("Expense splitting", "Split bills equally/unequally, by percentage or shares."),
    ("Group organization", "Create groups for ongoing or one-off expenses; simplify debts; support recurring expenses."),
    ("Settle up / payment recording", "Record cash or online payments when settling with friends (payment integrations supported)."),
    ("Convenience features", "Quick expense entry, offline mode, cloud sync, spending totals/categories, 7+ languages, and 100+ currencies."),
    ("Splitwise Pro (paid services/features)", "Receipt scanning, itemization, currency conversion, charts/graphs, expense search, default split settings, transaction import (US), early access to features, ad-free experience."),
    ("Multi-platform access (iOS, Android, web)", "Use Splitwise across mobile and web so group members can add expenses, check balances, and record settle-ups from different devices."),
]
svc_icons = {
    "Shared expense tracking":"<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M4 7h16M4 12h16M4 17h10' stroke='#1CC29F' stroke-width='1.8' stroke-linecap='round'/></svg>",
    "Balance tracking":"<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M4 7.5h10a2.5 2.5 0 0 1 0 5H7' stroke='#1CC29F' stroke-width='1.8' stroke-linecap='round'/><path d='M20 16.5H10a2.5 2.5 0 0 1 0-5h7' stroke='#127A63' stroke-width='1.8' stroke-linecap='round'/></svg>",
    "Expense splitting":"<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><circle cx='8' cy='8' r='3' stroke='#1CC29F' stroke-width='1.8'/><circle cx='16' cy='16' r='3' stroke='#127A63' stroke-width='1.8'/><path d='M7 17 17 7' stroke='#1CC29F' stroke-width='1.8' stroke-linecap='round'/></svg>",
    "Group organization":"<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2' stroke='#1CC29F' stroke-width='1.8'/><circle cx='9' cy='7' r='3' stroke='#127A63' stroke-width='1.8'/></svg>",
    "Settle up / payment recording":"<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M3 7h13a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H3V7Z' stroke='#1CC29F' stroke-width='1.8'/><circle cx='10' cy='12' r='2' stroke='#127A63' stroke-width='1.8'/></svg>",
    "Convenience features":"<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M13 2 4 14h7l-1 8 10-12h-7l0 0Z' stroke='#1CC29F' stroke-width='1.8' stroke-linejoin='round'/></svg>",
    "Splitwise Pro (paid services/features)":"<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='m12 3 2.5 5 5.5.8-4 3.9.9 5.6-4.9-2.6L7.1 18.3 8 12.7 4 8.8 9.5 8 12 3Z' stroke='#1CC29F' stroke-width='1.7' stroke-linejoin='round'/></svg>",
    "Multi-platform access (iOS, Android, web)":"<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M4 5h16v10H4V5Z' stroke='#1CC29F' stroke-width='1.8' stroke-linejoin='round'/><path d='M8 19h8' stroke='#127A63' stroke-width='1.8' stroke-linecap='round'/></svg>",
}
for i in range(0, len(services), 2):
    cols = st.columns(2)
    for col, (title, desc) in zip(cols, services[i:i+2]):
        with col:
            st.markdown(f'''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:130px;margin-bottom:12px;">
  <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;">
    <div style="width:34px;height:34px;border-radius:10px;background:#E8F8F2;border:1px solid #CFEFE5;display:flex;align-items:center;justify-content:center;">{svc_icons[title]}</div>
    <div style="font-weight:700;color:#127A63;font-size:15px;">{title}</div>
  </div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.7;">{desc}</div>
</div>''', unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 10px 0;">How Splitwise Works?</h2>', unsafe_allow_html=True)
steps = [
    ("Create a group or add friends", "Set up a group for a trip, housemates, couple, or any shared expense (or add friends directly).", '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2" stroke="#1CC29F" stroke-width="1.8"/><circle cx="9" cy="7" r="3" stroke="#127A63" stroke-width="1.8"/><path d="M19 8v6M16 11h6" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round"/></svg>'''),
    ("Add expenses as they happen", "Enter who paid, the amount, and what it was for. You can add expenses quickly on the go.", '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none"><circle cx="12" cy="12" r="8" stroke="#1CC29F" stroke-width="1.8"/><path d="M12 8v8M8 12h8" stroke="#127A63" stroke-width="1.8" stroke-linecap="round"/></svg>'''),
    ("Choose how to split the bill", "Split equally, unequally, by percentage, or by shares (depending on the situation).", '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none"><circle cx="7" cy="7" r="2.5" stroke="#1CC29F" stroke-width="1.8"/><circle cx="17" cy="17" r="2.5" stroke="#127A63" stroke-width="1.8"/><path d="M6 18 18 6" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round"/></svg>'''),
    ("Splitwise tracks balances automatically", "It calculates totals and shows who owes who, so everyone can see the running balance.", '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M4 19h16M7 16V9m5 7V5m5 11v-7" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round"/></svg>'''),
    ("Settle up", "When someone pays back, record a cash or online payment in Splitwise to mark balances as settled.", '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M3 7h13a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H3V7Z" stroke="#1CC29F" stroke-width="1.8"/><circle cx="10" cy="12" r="2" stroke="#127A63" stroke-width="1.8"/></svg>'''),
    ("Keep things organized over time", "Use groups, recurring expenses, categories, and multi-currency support (useful for trips) to keep shared finances clear.", '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M7 3v3M17 3v3M4 9h16M6 7h12a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V9a2 2 0 0 1 2-2Z" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round"/></svg>'''),
]
cols = st.columns(3)
for col, (title, desc, icon) in zip(cols, steps[:3]):
    with col:
        st.markdown(f'''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:170px;margin-bottom:12px;">
  <div style="width:38px;height:38px;border-radius:10px;background:#E8F8F2;border:1px solid #CFEFE5;display:flex;align-items:center;justify-content:center;margin-bottom:10px;">{icon}</div>
  <div style="font-weight:700;color:#127A63;font-size:15px;margin-bottom:6px;">{title}</div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.7;">{desc}</div>
</div>''', unsafe_allow_html=True)
cols2 = st.columns(3)
for col, (title, desc, icon) in zip(cols2, steps[3:]):
    with col:
        st.markdown(f'''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:170px;margin-bottom:12px;">
  <div style="width:38px;height:38px;border-radius:10px;background:#E8F8F2;border:1px solid #CFEFE5;display:flex;align-items:center;justify-content:center;margin-bottom:10px;">{icon}</div>
  <div style="font-weight:700;color:#127A63;font-size:15px;margin-bottom:6px;">{title}</div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.7;">{desc}</div>
</div>''', unsafe_allow_html=True)
st.markdown(
    '''
<div style="background:#F3FBF8;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px;margin-top:2px;color:#127A63;font-size:14px;line-height:1.7;">
  <strong>In short:</strong> Add expense → split it → Splitwise calculates balances → settle up and record payment.
</div>
''',
    unsafe_allow_html=True,
)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 10px 0;">Splitwise Translate / Language Support</h2>', unsafe_allow_html=True)
l1, l2, l3 = st.columns(3)
with l1:
    st.markdown('''
<div style="background:#F3FBF8;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:170px;margin-bottom:12px;">
  <div style="width:36px;height:36px;border-radius:10px;background:#FFFFFF;border:1px solid #CFEFE5;display:flex;align-items:center;justify-content:center;margin-bottom:10px;">
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none"><circle cx="12" cy="12" r="8" stroke="#1CC29F" stroke-width="1.8"/><path d="M2 12h20M12 2c2.5 2.8 4 6.2 4 10s-1.5 7.2-4 10c-2.5-2.8-4-6.2-4-10s1.5-7.2 4-10Z" stroke="#127A63" stroke-width="1.5"/></svg>
  </div>
  <div style="font-weight:700;color:#127A63;font-size:15px;margin-bottom:6px;">Language availability</div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.7;">Splitwise supports <strong>7+ languages</strong> (per the public homepage).</div>
</div>''', unsafe_allow_html=True)
with l2:
    st.markdown('''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:170px;margin-bottom:12px;">
  <div style="width:36px;height:36px;border-radius:10px;background:#E8F8F2;border:1px solid #CFEFE5;display:flex;align-items:center;justify-content:center;margin-bottom:10px;">
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2" stroke="#1CC29F" stroke-width="1.8"/><circle cx="9" cy="7" r="3" stroke="#127A63" stroke-width="1.8"/><path d="M20 8v6M17 11h6" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round"/></svg>
  </div>
  <div style="font-weight:700;color:#127A63;font-size:15px;margin-bottom:6px;">Why it matters</div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.7;">Makes it easier for users in different regions to track shared expenses and settle up in a familiar language, especially in mixed groups.</div>
</div>''', unsafe_allow_html=True)
with l3:
    st.markdown('''
<div style="background:#FFFDF3;border:1px solid #F1E7B8;border-radius:14px;padding:16px;min-height:170px;margin-bottom:12px;">
  <div style="width:36px;height:36px;border-radius:10px;background:#FFF7D6;border:1px solid #F1E7B8;display:flex;align-items:center;justify-content:center;margin-bottom:10px;">
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M12 8v5l3 2" stroke="#A07A00" stroke-width="1.8" stroke-linecap="round"/><circle cx="12" cy="12" r="8" stroke="#C9A227" stroke-width="1.8"/></svg>
  </div>
  <div style="font-weight:700;color:#6A5A1F;font-size:15px;margin-bottom:6px;">Verification note</div>
  <div style="color:#6A5A1F;font-size:13px;line-height:1.7;">The homepage does not list exact language names. Verify the full list from App Store / Google Play or in-app settings before publishing.</div>
</div>''', unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 10px 0;">More Splitwise Angles to Explore</h2>', unsafe_allow_html=True)
ideas = [
    ("Splitwise in India (context)", "Common use cases (flatmates, trips, office lunches), UPI/cash settlement behavior, and where friction happens before \"settled\".", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M3 6h18M3 12h18M3 18h18" stroke="#1CC29F" stroke-width="1.6"/><path d="M12 3v18" stroke="#127A63" stroke-width="1.2"/></svg>'''),
    ("Key features explained", "Short cards for Simplify debts, Recurring expenses, Multi-currency, Groups, Offline mode (what each means in plain language).", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M5 6h14M5 12h14M5 18h9" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round"/></svg>'''),
    ("Splitwise Pro plans/pricing (public)", "Free vs Pro comparison (only verified public details) and who Pro is for.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="m12 3 2.5 5 5.5.8-4 3.9.9 5.6-4.9-2.6L7.1 18.3 8 12.7 4 8.8 9.5 8 12 3Z" stroke="#1CC29F" stroke-width="1.7"/></svg>'''),
    ("Fairness Calculators", "What they are (from Splitwise About page) and how they support fairness in shared expenses.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M12 4v16M7 7h10" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round"/><path d="m6 7-2 4h4L6 7Zm12 0-2 4h4l-2-4Z" stroke="#127A63" stroke-width="1.6"/></svg>'''),
    ("Trust, privacy & security (public-safe)", "Account/security basics, cloud sync, and a note to avoid sensitive personal/payment data in project artifacts.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M12 3 19 6v5c0 5-3.5 7.5-7 9-3.5-1.5-7-4-7-9V6l7-3Z" stroke="#1CC29F" stroke-width="1.8"/></svg>'''),
    ("Limitations / gaps related to your metric", "Where users still get stuck before settling within 7 days (unclear splits, unrecorded outside payments, missing confirmations, awkward follow-ups) to motivate Settle Smart.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M12 8v5M12 16h.01" stroke="#127A63" stroke-width="1.8" stroke-linecap="round"/><path d="M10.3 4.5l-7 12A2 2 0 0 0 5 19.5h14a2 2 0 0 0 1.7-3l-7-12a2 2 0 0 0-3.4 0Z" stroke="#1CC29F" stroke-width="1.8"/></svg>'''),
    ("Splitwise vs Settle Smart", "Splitwise tracks/splits; Settle Smart helps the user resolve ambiguity and plan settlement (clear boundary).", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M7 7h11l-3-3M17 17H6l3 3" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'''),
    ("FAQ (from Splitwise Help Center)", "A few common questions (balances, groups, settle up, Pro) with source links.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><circle cx="12" cy="12" r="8" stroke="#1CC29F" stroke-width="1.8"/><path d="M9.5 9a2.8 2.8 0 0 1 5 1.7c0 1.8-2 2.2-2 4" stroke="#127A63" stroke-width="1.8" stroke-linecap="round"/><circle cx="12" cy="17" r=".8" fill="#127A63"/></svg>'''),
    ("Social proof / credibility", "Short press/testimonial highlights already shown on Splitwise homepage (with source).", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M14 9V5a3 3 0 0 0-3-3l-1 7-3 4v8h9a2 2 0 0 0 2-1.7l1-7a2 2 0 0 0-2-2.3H14Z" stroke="#1CC29F" stroke-width="1.7"/></svg>'''),
    ("Glossary", "Quick terms: IOU, settle up, simplify debts, recurring expense, split by shares/%.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M5 4h10a3 3 0 0 1 3 3v13H8a3 3 0 0 0-3 3V4Z" stroke="#1CC29F" stroke-width="1.8"/><path d="M8 8h7M8 12h6" stroke="#127A63" stroke-width="1.6" stroke-linecap="round"/></svg>'''),
    ("Simplify debts explained", "Show how Splitwise reduces the number of payments needed in a group by simplifying who pays whom, with a simple before/after example.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M4 7h10M4 12h7M4 17h4" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round"/><path d="M16 11l3 3-3 3M19 14h-6" stroke="#127A63" stroke-width="1.8" stroke-linecap="round"/></svg>'''),
    ("Multi-currency & travel use case", "Explain how Splitwise supports trips across currencies and why this matters for mixed-group travel expenses and settlements.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><circle cx="12" cy="12" r="8" stroke="#1CC29F" stroke-width="1.8"/><path d="M3 12h18M12 3c2.5 2.8 4 5.8 4 9s-1.5 6.2-4 9c-2.5-2.8-4-5.8-4-9s1.5-6.2 4-9Z" stroke="#127A63" stroke-width="1.4"/></svg>'''),
    ("Recurring expenses & household bills", "Cover rent, utilities, subscriptions, and other repeat shared costs where balances build up over time and need clear tracking.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M7 3v3M17 3v3M4 9h16M6 7h12a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V9a2 2 0 0 1 2-2Z" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round"/></svg>'''),
    ("Receipts, itemization & Pro workflow", "Show how receipt scanning/itemization helps split complex bills (restaurants/groceries) more accurately and reduce disputes.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M7 3h8l4 4v14l-2-1-2 1-2-1-2 1-2-1-2 1V3Z" stroke="#1CC29F" stroke-width="1.8"/><path d="M9 8h6M9 12h6M9 16h4" stroke="#127A63" stroke-width="1.6" stroke-linecap="round"/></svg>'''),
    ("Settlement behavior & trust gaps", "Map real-world issues: paid outside app, forgot to record, partial payments, and 'I thought it was settled' moments that delay closure.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M12 3 19 6v5c0 5-3.5 7.5-7 9-3.5-1.5-7-4-7-9V6l7-3Z" stroke="#1CC29F" stroke-width="1.8"/><path d="M9.5 10.5 11 12l3.5-4" stroke="#127A63" stroke-width="1.7" stroke-linecap="round"/></svg>'''),
    ("User journey map (add -> split -> settle)", "Visualize the end-to-end Splitwise journey and highlight drop-off points before settlement is complete within 7 days.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><circle cx="5" cy="12" r="2" stroke="#1CC29F" stroke-width="1.7"/><circle cx="12" cy="12" r="2" stroke="#127A63" stroke-width="1.7"/><circle cx="19" cy="12" r="2" stroke="#1CC29F" stroke-width="1.7"/><path d="M7 12h3M14 12h3" stroke="#1CC29F" stroke-width="1.7" stroke-linecap="round"/></svg>'''),
    ("Groups, friends & activity views", "Explain how the Groups/Friends/Activity/Account tabs help users track who owes what and where to follow up next.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M16 11a2 2 0 1 0-2-2 2 2 0 0 0 2 2ZM8 11a2 2 0 1 0-2-2 2 2 0 0 0 2 2Z" stroke="#127A63" stroke-width="1.7"/><path d="M3 19c0-2.2 1.8-4 4-4h2c2.2 0 4 1.8 4 4M13 15h2c2.2 0 4 1.8 4 4" stroke="#1CC29F" stroke-width="1.7" stroke-linecap="round"/></svg>'''),
    ("Offline mode & sync reliability", "Cover how Splitwise works when connectivity is spotty and why sync clarity matters for shared expense confidence.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M3 7h11v8H3z" stroke="#1CC29F" stroke-width="1.8"/><path d="M14 10h3l2 2v3h-5v-5Z" stroke="#127A63" stroke-width="1.7"/><path d="M7 18a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Zm9 0a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Z" fill="#127A63"/></svg>'''),
    ("Comments, notes & expense context", "How comments and notes on expenses help groups remember why a charge exists and reduce confusion later.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M4 5h16v10H8l-4 4V5Z" stroke="#1CC29F" stroke-width="1.8" stroke-linejoin="round"/><path d="M8 9h8M8 12h5" stroke="#127A63" stroke-width="1.6" stroke-linecap="round"/></svg>'''),
    ("Unequal splits & edge cases", "Cover splits by shares/percentages, exact amounts, refunds, and partial payments that commonly create balance confusion.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><circle cx="8" cy="8" r="3" stroke="#1CC29F" stroke-width="1.7"/><circle cx="16" cy="16" r="3" stroke="#127A63" stroke-width="1.7"/><path d="M7 17 17 7" stroke="#1CC29F" stroke-width="1.7" stroke-linecap="round"/></svg>'''),
    ("Spending totals & export visibility", "Highlight how totals/charts/exports (including Pro features) can help users review spending and confirm what is still owed.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M4 19h16M6 16V9M12 16V5M18 16v-7" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round"/></svg>'''),
    ("Payment integrations & settle-up flow", "Public-safe view of how Splitwise supports recording payments and connecting to payment options in supported regions.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><rect x="3" y="6" width="18" height="12" rx="2" stroke="#1CC29F" stroke-width="1.8"/><path d="M3 10h18" stroke="#127A63" stroke-width="1.6"/><path d="M7 15h4" stroke="#127A63" stroke-width="1.6" stroke-linecap="round"/></svg>'''),
    ("Accessibility & localization", "Explore language support, simple UI patterns, and why clear wording matters for users settling shared expenses quickly.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M4 5h8v4H4zM12 15h8v4h-8z" stroke="#1CC29F" stroke-width="1.7"/><path d="M12 7h4c1.7 0 3 1.3 3 3v1M12 17H8c-1.7 0-3-1.3-3-3v-1" stroke="#127A63" stroke-width="1.7" stroke-linecap="round"/></svg>'''),
    ("Notifications & activity awareness (context)", "Public-safe look at how activity updates can surface changes, while noting this project does not send nudges/reminders to people who owe money.", '''<svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M12 4a4 4 0 0 0-4 4v3l-2 2v1h12v-1l-2-2V8a4 4 0 0 0-4-4Z" stroke="#1CC29F" stroke-width="1.8"/><path d="M9.5 17a2.7 2.7 0 0 0 5 0" stroke="#127A63" stroke-width="1.7" stroke-linecap="round"/></svg>'''),
]
for i in range(0, len(ideas), 2):
    cols = st.columns(2)
    for col, (title, desc, icon) in zip(cols, ideas[i:i+2]):
        with col:
            st.markdown(f'''
<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;min-height:120px;margin-bottom:12px;">
  <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;">
    <div style="width:34px;height:34px;border-radius:10px;background:#E8F8F2;border:1px solid #CFEFE5;display:flex;align-items:center;justify-content:center;">{icon}</div>
    <div style="font-weight:700;color:#127A63;font-size:14px;">{title}</div>
  </div>
  <div style="color:#2F5E57;font-size:13px;line-height:1.7;">{desc}</div>
</div>''', unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 10px 0;">Splitwise vs Settle Smart</h2>', unsafe_allow_html=True)
rows = [
    ("Primary role", "Track shared expenses, split bills, show balances, and help record settlements.", "Help a user understand one shared expense and plan how to fully settle it within 7 days."),
    ("Core job", "Ledger/splitting system (who owes who).", "Pre-settlement clarity workflow (is this actually ready to settle?)."),
    ("Input", "Expense details entered into Splitwise (amount, payer, participants, splits, payments).", "User-provided expense context + optional messy notes (role labels only)."),
    ("AI role", "Not the core workflow in this project context.", "AI-native: parses messy context, checks math/consistency, flags ambiguity, suggests user-only next steps."),
    ("Handles messy cases", "Tracks what is entered; ambiguity can remain if records are unclear.", "Explicitly flags math mismatches, missing confirmations, disputes, and unrecorded outside payments."),
    ("Output", "Balances, expense history, split details, settlement records.", "Plain-language summary, trust checks, ambiguity flags, 7-day checklist, user-only actions, manual-copy drafts."),
    ("Money movement", "Can support recording payments / payment integrations (product capability).", "Does not move money, hold payment credentials, or change UPI/payment flows."),
    ("Contacting others", "User manages sharing/communication in normal product use.", "Does not contact anyone and does not send reminders/nudges automatically."),
    ("User control", "User records/edits expenses and settlements.", "User verifies facts and decides actions; drafts are manual-copy only."),
    ("Best for", "Ongoing shared-expense tracking across groups.", "Resolving confusion/blockers before marking an expense as fully settled."),
]
hdr1, hdr2 = st.columns(2)
with hdr1:
    st.markdown('<div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:12px;padding:12px 14px;font-weight:800;color:#127A63;text-align:center;margin-bottom:8px;">Splitwise</div>', unsafe_allow_html=True)
with hdr2:
    st.markdown('<div style="background:#E8F8F2;border:1px solid #BFE8DB;border-radius:12px;padding:12px 14px;font-weight:800;color:#127A63;text-align:center;margin-bottom:8px;">Settle Smart</div>', unsafe_allow_html=True)
for area, sw, ss in rows:
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f'''<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:12px;padding:12px 14px;min-height:96px;margin-bottom:10px;"><div style="font-size:11px;font-weight:700;color:#6B8F89;margin-bottom:4px;text-transform:uppercase;">{area}</div><div style="color:#2F5E57;font-size:13px;line-height:1.7;">{sw}</div></div>''', unsafe_allow_html=True)
    with c2:
        st.markdown(f'''<div style="background:#F7FFFC;border:1px solid #BFE8DB;border-radius:12px;padding:12px 14px;min-height:96px;margin-bottom:10px;"><div style="font-size:11px;font-weight:700;color:#1FAE8F;margin-bottom:4px;text-transform:uppercase;">{area}</div><div style="color:#2F5E57;font-size:13px;line-height:1.7;">{ss}</div></div>''', unsafe_allow_html=True)
st.markdown(
    '''
<div style="background:#F3FBF8;border:1px solid #D7EFE7;border-radius:14px;padding:14px 16px;margin-top:4px;color:#127A63;font-size:14px;line-height:1.7;">
  <strong>Boundary (simple):</strong> Splitwise is the system of record for shared expenses; Settle Smart is a user-side AI assistant for settlement clarity and next-step planning.
</div>
''',
    unsafe_allow_html=True,
)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 10px 0;">Settle Smart - Features &amp; Categories</h2>', unsafe_allow_html=True)
cats = [
    ("Core Product Features", "Core", "#E8F8F2", "#127A63", [
        "Expense context intake (amount, payer, participants/shares, status, goal).",
        "Messy-notes input (role labels only: Me / Friend A / Friend B).",
        "Settlement status view: ready to settle / needs review / blocked.",
        "7-day settlement focus (within 7 days of being added).",
    ], "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><rect x='3' y='4' width='18' height='16' rx='2' stroke='#1CC29F' stroke-width='1.8'/><path d='M7 8h10M7 12h6' stroke='#127A63' stroke-width='1.8' stroke-linecap='round'/></svg>"),
    ("AI & Analysis Features", "AI", "#F7FAFF", "#3A6EA5", [
        "Messy-input parsing into structured expense details.",
        "Math/consistency checks (shares vs total, participant count).",
        "Ambiguity detection (missing confirmation, dispute, unrecorded outside payment).",
        "No-guessing behavior (labels assumptions, asks for verification).",
    ], "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M12 3v3M12 18v3M4.2 7.2l2.1 2.1M17.7 14.7l2.1 2.1M3 12h3M18 12h3' stroke='#1CC29F' stroke-width='1.6' stroke-linecap='round'/><circle cx='12' cy='12' r='3' stroke='#127A63' stroke-width='1.8'/></svg>"),
    ("Trust, Clarity & Decision Support", "Trust", "#FFFDF3", "#6A5A1F", [
        "Plain-language summary (settled vs unclear).",
        "Balance/split view based on provided split.",
        "Trust checks before marking settled.",
        "Missing-info questions for what still needs confirmation.",
    ], "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M12 3 19 6v5c0 5-3.5 7.5-7 9-3.5-1.5-7-4-7-9V6l7-3Z' stroke='#1CC29F' stroke-width='1.8'/><path d='m9 12 2 2 4-5' stroke='#127A63' stroke-width='1.8' stroke-linecap='round'/></svg>"),
    ("Action & Planning Features", "Action", "#F3FBF8", "#127A63", [
        "User-only next actions (verify, correct split, update record, etc.).",
        "7-day personal checklist to move from unclear to ready to settle.",
        "Manual-copy drafts for clarification/record updates (no auto-send).",
    ], "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M9 11l2 2 4-5' stroke='#127A63' stroke-width='1.8' stroke-linecap='round'/><path d='M20 12a8 8 0 1 1-2.3-5.7' stroke='#1CC29F' stroke-width='1.8' stroke-linecap='round'/></svg>"),
    ("Control & Status Tracking", "Control", "#FFFFFF", "#127A63", [
        "User-controlled statuses: needs review / clarified / record updated / settled.",
        "Audit-friendly case view for analysis and outcome review.",
    ], "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M4 7h10M4 12h10M4 17h6' stroke='#1CC29F' stroke-width='1.8' stroke-linecap='round'/><circle cx='18' cy='17' r='3' stroke='#127A63' stroke-width='1.6'/></svg>"),
    ("Safety & Guardrails (Hard Constraints)", "Guardrails", "#FFF8F7", "#8A1F1F", [
        "No money movement and no payment credentials.",
        "No contacting anyone on the user’s behalf.",
        "No automated reminders/nudges to people who owe money.",
        "No incentives/rewards/gamification; no UPI/payment flow changes.",
        "Privacy boundary: no UPI IDs, bank details, screenshots, phone numbers, or real names.",
    ], "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M12 3 19 6v5c0 5-3.5 7.5-7 9-3.5-1.5-7-4-7-9V6l7-3Z' stroke='#C94A4A' stroke-width='1.8'/><path d='M9 9l6 6M15 9l-6 6' stroke='#8A1F1F' stroke-width='1.6' stroke-linecap='round'/></svg>"),
]
for i in range(0, len(cats), 3):
    cols = st.columns(3)
    for col, (title, badge, bg, accent, items, icon) in zip(cols, cats[i:i+3]):
        with col:
            lis = "".join([f"<li style='margin-bottom:6px;'>{it}</li>" for it in items])
            st.markdown(f'''
<div style="background:{bg};border:1px solid #D7EFE7;border-radius:16px;padding:16px;min-height:300px;margin-bottom:12px;box-shadow:0 1px 2px rgba(0,0,0,0.03);">
  <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:10px;">
    <div style="width:36px;height:36px;border-radius:10px;background:#FFFFFF;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;">{icon}</div>
    <div style="background:#FFFFFF;color:{accent};border:1px solid #D7EFE7;border-radius:999px;padding:4px 10px;font-size:11px;font-weight:700;">{badge}</div>
  </div>
  <div style="font-weight:800;color:{accent};font-size:15px;line-height:1.35;margin-bottom:10px;">{title}</div>
  <ul style="margin:0 0 0 18px;padding:0;color:#2F5E57;font-size:13px;line-height:1.7;">{lis}</ul>
</div>''', unsafe_allow_html=True)


# --- More Splitwise content (expanded) ---
st.markdown('<h2 style="color:#1CC29F;margin:14px 0 6px 0;">How a Typical Splitwise Flow Works</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:14px;">From creating a group to closing the loop on balances - the typical Splitwise journey.</div>', unsafe_allow_html=True)

flow_steps = [
    ("01", "Create group", "Make a group for a trip, flat, couple, or event and add people.", "#E8F8F2", "<svg width='22' height='22' viewBox='0 0 24 24' fill='none'><path d='M16 11a2 2 0 1 0-2-2 2 2 0 0 0 2 2ZM8 11a2 2 0 1 0-2-2 2 2 0 0 0 2 2Z' stroke='#127A63' stroke-width='1.7'/><path d='M3 19c0-2.2 1.8-4 4-4h2c2.2 0 4 1.8 4 4M13 15h2c2.2 0 4 1.8 4 4' stroke='#1CC29F' stroke-width='1.7' stroke-linecap='round'/></svg>"),
    ("02", "Add expense", "Enter amount, who paid, and who was involved in the expense.", "#F3FBF8", "<svg width='22' height='22' viewBox='0 0 24 24' fill='none'><path d='M12 5v14M5 12h14' stroke='#1CC29F' stroke-width='1.8' stroke-linecap='round'/><circle cx='12' cy='12' r='8' stroke='#127A63' stroke-width='1.6'/></svg>"),
    ("03", "Choose split type", "Split equally or use unequal amounts, percentages, or shares.", "#FFFDF3", "<svg width='22' height='22' viewBox='0 0 24 24' fill='none'><circle cx='12' cy='12' r='8' stroke='#1CC29F' stroke-width='1.7'/><path d='M12 4v16M4 12h16' stroke='#127A63' stroke-width='1.4'/></svg>"),
    ("04", "Review balances", "Splitwise calculates who owes whom based on the group history.", "#F7FAFF", "<svg width='22' height='22' viewBox='0 0 24 24' fill='none'><path d='M4 19h16M7 16V9m5 7V5m5 11v-7' stroke='#1CC29F' stroke-width='1.8' stroke-linecap='round'/></svg>"),
    ("05", "Settle up / record", "Record a payment when money is paid back so balances close cleanly.", "#EAF9F4", "<svg width='22' height='22' viewBox='0 0 24 24' fill='none'><path d='M20 7 9.5 17.5 4 12' stroke='#1CC29F' stroke-width='1.9' stroke-linecap='round' stroke-linejoin='round'/><circle cx='12' cy='12' r='9' stroke='#127A63' stroke-width='1.4' opacity='.35'/></svg>"),
]

cards = []
for num, title, desc, bg, icon in flow_steps:
    cards.append(
        "<div style=\"flex:1 1 180px;min-width:170px;max-width:240px;position:relative;\">"
        f"<div style=\"background:{bg};border:1px solid #D7EFE7;border-radius:18px;padding:18px 16px 16px 16px;min-height:210px;box-shadow:0 2px 8px rgba(18,122,99,0.05);\">"
        "<div style=\"display:flex;align-items:center;justify-content:space-between;margin-bottom:14px;\">"
        f"<div style=\"width:44px;height:44px;border-radius:14px;background:#FFFFFF;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;box-shadow:0 1px 2px rgba(0,0,0,0.04);\">{icon}</div>"
        f"<div style=\"font-size:12px;font-weight:800;color:#1CC29F;background:#FFFFFF;border:1px solid #D7EFE7;border-radius:999px;padding:4px 10px;letter-spacing:0.4px;\">STEP {num}</div>"
        "</div>"
        f"<div style=\"font-weight:800;color:#127A63;font-size:15px;line-height:1.35;margin-bottom:8px;\">{title}</div>"
        f"<div style=\"color:#2F5E57;font-size:12.5px;line-height:1.7;\">{desc}</div>"
        "</div></div>"
    )

arrow = "<div style=\"flex:0 0 28px;display:flex;align-items:center;justify-content:center;color:#9ACFC0;font-size:22px;font-weight:700;padding-bottom:20px;\">&#8250;</div>"
flow_html = '<div style="display:flex;gap:10px;align-items:stretch;flex-wrap:wrap;margin:6px 0 8px 0;">'
for i, card in enumerate(cards):
    flow_html += card
    if i < len(cards) - 1:
        flow_html += arrow
flow_html += '</div>'
flow_html += '<div style="margin:4px 0 14px 0;padding:12px 14px;background:#F7FCFA;border:1px dashed #BFE8D8;border-radius:12px;color:#4F6F69;font-size:12px;line-height:1.7;"><span style="font-weight:700;color:#127A63;">Key idea:</span> Splitwise makes tracking and splitting easy - but settlement can still stall when details are unclear, payments happen outside the app, or confirmations are missing.</div>'
st.markdown(flow_html, unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:6px 0 6px 0;">Split Types Deep-Dive</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:14px;">Different bills need different split logic — here’s how the common Splitwise split types work.</div>', unsafe_allow_html=True)

split_rows = [
    ("Equal split", "Total is divided evenly among selected people.", "Dinner bill of Rs 1,200 split among 4 people = Rs 300 each.", "Most common", "#E8F8F2", "<svg width='20' height='20' viewBox='0 0 24 24' fill='none'><circle cx='7' cy='7' r='2' stroke='#127A63' stroke-width='1.6'/><circle cx='17' cy='7' r='2' stroke='#127A63' stroke-width='1.6'/><circle cx='7' cy='17' r='2' stroke='#127A63' stroke-width='1.6'/><circle cx='17' cy='17' r='2' stroke='#127A63' stroke-width='1.6'/><path d='M9 7h6M7 9v6M17 9v6M9 17h6' stroke='#1CC29F' stroke-width='1.4'/></svg>"),
    ("Unequal amounts", "Assign exact amounts to each person.", "One person ordered extra item; pays Rs 500 while others pay Rs 300.", "Exact control", "#F3FBF8", "<svg width='20' height='20' viewBox='0 0 24 24' fill='none'><path d='M4 7h16M4 12h10M4 17h7' stroke='#1CC29F' stroke-width='1.8' stroke-linecap='round'/><path d='M17 14v6M14 17h6' stroke='#127A63' stroke-width='1.6' stroke-linecap='round'/></svg>"),
    ("Percentages", "Assign percent shares that add up to 100%.", "Roommate A pays 60%, Roommate B pays 40% of rent utility add-on.", "% based", "#FFFDF3", "<svg width='20' height='20' viewBox='0 0 24 24' fill='none'><circle cx='12' cy='12' r='8' stroke='#1CC29F' stroke-width='1.7'/><path d='M12 4v8l5 3' stroke='#127A63' stroke-width='1.7' stroke-linecap='round'/></svg>"),
    ("Shares / units", "Assign shares (e.g., 2 shares vs 1 share).", "Trip room split where one person gets a larger room (2 shares vs 1).", "Ratio based", "#F7FAFF", "<svg width='20' height='20' viewBox='0 0 24 24' fill='none'><path d='M7 7h4v10H7zM13 10h4v7h-4z' stroke='#1CC29F' stroke-width='1.7'/><path d='M5 17h14' stroke='#127A63' stroke-width='1.6' stroke-linecap='round'/></svg>"),
    ("Adjustments / refunds", "Handle refunds or partial corrections by adding/updating records.", "One person gets refunded for a cancelled ticket; balances need correction.", "Fix & correct", "#FFF8F7", "<svg width='20' height='20' viewBox='0 0 24 24' fill='none'><path d='M7 8 3 12l4 4M17 8l4 4-4 4' stroke='#1CC29F' stroke-width='1.7' stroke-linecap='round'/><path d='M9 12h6' stroke='#127A63' stroke-width='1.7' stroke-linecap='round'/></svg>"),
]

split_html = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin:6px 0 14px 0;">'
for name, desc, ex, tag, bg, icon in split_rows:
    split_html += (
        f"<div style=\"background:{bg};border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);min-height:190px;\">"
        "<div style=\"display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:12px;\">"
        f"<div style=\"width:40px;height:40px;border-radius:12px;background:#FFFFFF;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;\">{icon}</div>"
        f"<div style=\"font-size:10px;font-weight:800;color:#127A63;background:#FFFFFF;border:1px solid #D7EFE7;border-radius:999px;padding:4px 9px;letter-spacing:0.3px;text-transform:uppercase;\">{tag}</div>"
        "</div>"
        f"<div style=\"font-weight:800;color:#127A63;font-size:15px;line-height:1.3;margin-bottom:6px;\">{name}</div>"
        f"<div style=\"color:#2F5E57;font-size:12.5px;line-height:1.7;margin-bottom:10px;\">{desc}</div>"
        f"<div style=\"background:#FFFFFF;border:1px solid #E6F3EE;border-radius:10px;padding:9px 10px;color:#4F6F69;font-size:11.5px;line-height:1.6;\"><span style=\"font-weight:700;color:#127A63;\">Example:</span> {ex}</div>"
        "</div>"
    )
split_html += '</div>'
st.markdown(split_html, unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">Settle Up vs Record Payment</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:14px;">They sound similar, but they solve different problems in the settlement flow.</div>', unsafe_allow_html=True)

su_html = """
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:14px;margin:6px 0 10px 0;">
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:18px;padding:18px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:14px;">
      <div style="display:flex;align-items:center;gap:10px;">
        <div style="width:42px;height:42px;border-radius:12px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M20 7 9.5 17.5 4 12" stroke="#1CC29F" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>
        </div>
        <div>
          <div style="font-weight:800;color:#127A63;font-size:16px;line-height:1.2;">Settle Up</div>
          <div style="font-size:11px;color:#5F7C76;margin-top:2px;">The goal: clear the balance</div>
        </div>
      </div>
      <div style="font-size:10px;font-weight:800;color:#127A63;background:#E8F8F2;border:1px solid #CFEADF;border-radius:999px;padding:5px 10px;">OUTCOME</div>
    </div>
    <div style="margin-bottom:10px;">
      <div style="font-size:11px;font-weight:700;color:#127A63;text-transform:uppercase;letter-spacing:0.3px;margin-bottom:4px;">What it means</div>
      <div style="color:#2F5E57;font-size:13px;line-height:1.7;">Used when people want to clear balances between them. The goal is to bring the owed amount down to zero (fully or partially).</div>
    </div>
    <div style="margin-bottom:10px;">
      <div style="font-size:11px;font-weight:700;color:#127A63;text-transform:uppercase;letter-spacing:0.3px;margin-bottom:4px;">When it happens</div>
      <div style="color:#2F5E57;font-size:13px;line-height:1.7;">After everyone agrees on the amount and the payer/receiver confirms the balance is resolved.</div>
    </div>
    <div style="background:#FFF8F2;border:1px solid #F3DFC9;border-radius:12px;padding:10px 12px;">
      <div style="font-size:11px;font-weight:800;color:#A35A1F;margin-bottom:4px;">Common confusion</div>
      <div style="color:#6A4A2F;font-size:12px;line-height:1.65;">“We settled on UPI” — but nobody recorded it in Splitwise, so the app still shows an open balance.</div>
    </div>
  </div>

  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:18px;padding:18px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:14px;">
      <div style="display:flex;align-items:center;gap:10px;">
        <div style="width:42px;height:42px;border-radius:12px;background:#F3FBF8;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M4 7h16M4 12h16M4 17h10" stroke="#1CC29F" stroke-width="1.8" stroke-linecap="round"/><path d="M17 16l2 2 3-4" stroke="#127A63" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>
        </div>
        <div>
          <div style="font-weight:800;color:#127A63;font-size:16px;line-height:1.2;">Record Payment</div>
          <div style="font-size:11px;color:#5F7C76;margin-top:2px;">The action: log the payment</div>
        </div>
      </div>
      <div style="font-size:10px;font-weight:800;color:#127A63;background:#F3FBF8;border:1px solid #CFEADF;border-radius:999px;padding:5px 10px;">APP RECORD</div>
    </div>
    <div style="margin-bottom:10px;">
      <div style="font-size:11px;font-weight:700;color:#127A63;text-transform:uppercase;letter-spacing:0.3px;margin-bottom:4px;">What it means</div>
      <div style="color:#2F5E57;font-size:13px;line-height:1.7;">A record in the app that a payment happened. This keeps balances accurate when money was paid in cash/UPI/bank transfer outside the app.</div>
    </div>
    <div style="margin-bottom:10px;">
      <div style="font-size:11px;font-weight:700;color:#127A63;text-transform:uppercase;letter-spacing:0.3px;margin-bottom:4px;">When it happens</div>
      <div style="color:#2F5E57;font-size:13px;line-height:1.7;">When someone actually pays and the group needs the Splitwise balance to reflect that payment.</div>
    </div>
    <div style="background:#FFF8F2;border:1px solid #F3DFC9;border-radius:12px;padding:10px 12px;">
      <div style="font-size:11px;font-weight:800;color:#A35A1F;margin-bottom:4px;">Common confusion</div>
      <div style="color:#6A4A2F;font-size:12px;line-height:1.65;">Payment was recorded, but amount/sender/receiver details were wrong — so the balance still looks off.</div>
    </div>
  </div>
</div>
<div style="margin:0 0 14px 0;padding:12px 14px;background:#F7FCFA;border:1px dashed #BFE8D8;border-radius:12px;color:#4F6F69;font-size:12px;line-height:1.7;">
<span style="font-weight:700;color:#127A63;">Key difference:</span> <b>Settle up</b> is the real-world outcome (balance cleared). <b>Record payment</b> is the app action that makes Splitwise reflect that outcome accurately.
</div>
"""
st.markdown(su_html, unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">Group Roles / Use Patterns</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:14px;">Splitwise is used differently across group types — and each pattern creates different settlement friction.</div>', unsafe_allow_html=True)

patterns = [
    ("Flatmates", "Recurring rent, utilities, and groceries; balances accumulate over time and need regular cleanup.", "Watch for: stale monthly balances", "#E8F8F2", "<svg width='20' height='20' viewBox='0 0 24 24' fill='none'><path d='M3 10.5 12 3l9 7.5' stroke='#1CC29F' stroke-width='1.8' stroke-linecap='round'/><path d='M5 9.5V21h14V9.5' stroke='#127A63' stroke-width='1.7' stroke-linecap='round'/></svg>"),
    ("Trips", "Many expenses in short bursts, mixed payers, and sometimes multi-currency needs.", "Watch for: messy post-trip settlement", "#F7FAFF", "<svg width='20' height='20' viewBox='0 0 24 24' fill='none'><path d='M3 8h18l-2 11H5L3 8Z' stroke='#1CC29F' stroke-width='1.7'/><path d='M8 8V6a4 4 0 0 1 8 0v2' stroke='#127A63' stroke-width='1.7'/></svg>"),
    ("Couples", "Frequent small shared spends where fairness and clarity matter more than complex accounting.", "Watch for: many small unresolved IOUs", "#FFFDF3", "<svg width='20' height='20' viewBox='0 0 24 24' fill='none'><path d='M12 20s-7-4.4-7-10a4 4 0 0 1 7-2 4 4 0 0 1 7 2c0 5.6-7 10-7 10Z' stroke='#1CC29F' stroke-width='1.7'/></svg>"),
    ("Office lunches / events", "One person pays quickly; reimbursement and confirmation can get delayed.", "Watch for: forgotten reimbursements", "#F3FBF8", "<svg width='20' height='20' viewBox='0 0 24 24' fill='none'><path d='M7 7h10v10H7z' stroke='#1CC29F' stroke-width='1.7'/><path d='M9 4v3M15 4v3M7 11h10' stroke='#127A63' stroke-width='1.6' stroke-linecap='round'/></svg>"),
]

pat_html = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin:6px 0 14px 0;">'
for title, desc, watch, bg, icon in patterns:
    pat_html += (
        f"<div style=\"background:{bg};border:1px solid #D7EFE7;border-radius:16px;padding:16px;min-height:185px;box-shadow:0 2px 8px rgba(18,122,99,0.04);\">"
        f"<div style=\"width:42px;height:42px;border-radius:12px;background:#FFFFFF;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;margin-bottom:12px;\">{icon}</div>"
        f"<div style=\"font-weight:800;color:#127A63;font-size:15px;line-height:1.3;margin-bottom:6px;\">{title}</div>"
        f"<div style=\"color:#2F5E57;font-size:12.5px;line-height:1.7;margin-bottom:10px;\">{desc}</div>"
        f"<div style=\"display:inline-block;background:#FFFFFF;border:1px solid #E6F3EE;border-radius:999px;padding:5px 9px;color:#6A5A1F;font-size:10.5px;font-weight:700;line-height:1.4;\">{watch}</div>"
        "</div>"
    )
pat_html += '</div>'
st.markdown(pat_html, unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">India Settlement Reality</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:14px;">How shared expenses actually get settled in India — and why balances often stay “open” longer than they should.</div>', unsafe_allow_html=True)

india_points = [
    ("Paid outside, record lags", "UPI/cash/bank transfer often happens outside Splitwise, so the app balance can stay stale until someone records it.", "<svg width='20' height='20' viewBox='0 0 24 24' fill='none'><path d='M7 7h10v10H7z' stroke='#1CC29F' stroke-width='1.7'/><path d='M9 12h6M12 9v6' stroke='#127A63' stroke-width='1.6' stroke-linecap='round'/></svg>", "#F7FCFA"),
    ("Settled in real life, not in app", "People may settle quickly in real life but forget to update the record, causing “looks unpaid” confusion.", "<svg width='20' height='20' viewBox='0 0 24 24' fill='none'><path d='M12 3v4M12 17v4M4 12H2M22 12h-2' stroke='#1CC29F' stroke-width='1.6' stroke-linecap='round'/><circle cx='12' cy='12' r='4' stroke='#127A63' stroke-width='1.7'/></svg>", "#FFFDF3"),
    ("Micro-balances pile up", "Small group expenses (food, cabs, groceries) create frequent micro-balances that are easy to ignore.", "<svg width='20' height='20' viewBox='0 0 24 24' fill='none'><path d='M4 19h16M7 16V9m5 7V5m5 11v-7' stroke='#1CC29F' stroke-width='1.8' stroke-linecap='round'/></svg>", "#F3FBF8"),
    ("Mixed payment modes", "UPI + cash + one person paying later increases reconciliation friction and makes “who owes what” unclear.", "<svg width='20' height='20' viewBox='0 0 24 24' fill='none'><path d='M3 7h18v10H3z' stroke='#1CC29F' stroke-width='1.7'/><path d='M7 12h4M15 12h2' stroke='#127A63' stroke-width='1.7' stroke-linecap='round'/></svg>", "#F7FAFF"),
    ("Context gets lost in chats", "Expense details are often scattered across WhatsApp messages, making it hard to confirm the final split later.", "<svg width='20' height='20' viewBox='0 0 24 24' fill='none'><path d='M4 5h16v10H8l-4 4V5Z' stroke='#1CC29F' stroke-width='1.7' stroke-linejoin='round'/><path d='M8 9h8M8 12h5' stroke='#127A63' stroke-width='1.5' stroke-linecap='round'/></svg>", "#FFFFFF"),
    ("Small amounts get deprioritized", "Low-value dues feel “not worth chasing,” but they accumulate and reduce trust in the final balance.", "<svg width='20' height='20' viewBox='0 0 24 24' fill='none'><path d='M12 3v18M7 7c0-1.7 2.2-3 5-3s5 1.3 5 3-2.2 3-5 3-5 1.3-5 3 2.2 3 5 3 5-1.3 5-3' stroke='#1CC29F' stroke-width='1.7' stroke-linecap='round'/></svg>", "#F7FCFA"),
    ("Splits change after the fact", "Plans change (someone drops out, item added/removed), but the expense record is not updated consistently.", "<svg width='20' height='20' viewBox='0 0 24 24' fill='none'><path d='M7 7h11l-3-3M17 17H6l3 3' stroke='#1CC29F' stroke-width='1.7' stroke-linecap='round' stroke-linejoin='round'/></svg>", "#FFFDF3"),
    ("No clear owner for closure", "Everyone assumes someone else will check/settle, so the expense stays unresolved past the 7-day window.", "<svg width='20' height='20' viewBox='0 0 24 24' fill='none'><circle cx='12' cy='8' r='3' stroke='#127A63' stroke-width='1.7'/><path d='M5 20c0-3.3 2.7-6 7-6s7 2.7 7 6' stroke='#1CC29F' stroke-width='1.7' stroke-linecap='round'/></svg>", "#F3FBF8"),
    ("Partial payments create confusion", "Someone pays part now and promises the rest later, but the remaining amount is not tracked clearly.", "<svg width='20' height='20' viewBox='0 0 24 24' fill='none'><path d='M12 3v18M7 8c0-1.7 2.2-3 5-3s5 1.3 5 3-2.2 3-5 3-5 1.3-5 3 2.2 3 5 3 5-1.3 5-3' stroke='#1CC29F' stroke-width='1.7' stroke-linecap='round'/></svg>", "#FFFDF3"),
    ("Proof exists, context missing", "A UPI screenshot or bank SMS may exist, but it is not linked to the exact expense/split in the group record.", "<svg width='20' height='20' viewBox='0 0 24 24' fill='none'><path d='M7 3h7l5 5v13H7z' stroke='#1CC29F' stroke-width='1.7' stroke-linejoin='round'/><path d='M14 3v5h5M9 13h6M9 17h4' stroke='#127A63' stroke-width='1.5' stroke-linecap='round'/></svg>", "#F7FAFF"),
]

india_html = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:6px 0 10px 0;">'
for title, desc, icon, bg in india_points:
    india_html += (
        f"<div style=\"background:{bg};border:1px solid #D7EFE7;border-radius:16px;padding:16px;min-height:165px;box-shadow:0 2px 8px rgba(18,122,99,0.04);\">"
        f"<div style=\"width:42px;height:42px;border-radius:12px;background:#FFFFFF;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;margin-bottom:12px;\">{icon}</div>"
        f"<div style=\"font-weight:800;color:#127A63;font-size:14px;line-height:1.35;margin-bottom:6px;\">{title}</div>"
        f"<div style=\"color:#2F5E57;font-size:12.5px;line-height:1.7;\">{desc}</div>"
        "</div>"
    )
india_html += '</div>'
india_html += '<div style="margin:0 0 14px 0;padding:12px 14px;background:#FFFDF3;border:1px solid #EFE7C8;border-radius:12px;color:#5A4F1F;font-size:12px;line-height:1.7;"><span style="font-weight:700;color:#6A5A1F;">Why this matters:</span> These patterns create delays and ambiguity before an expense is fully settled — directly affecting the 7-day settlement metric.</div>'
st.markdown(india_html, unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">Common Friction Moments Before Settlement</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:14px;">The moments where shared expenses usually get stuck before they are fully settled.</div>', unsafe_allow_html=True)

frictions = [
    ("Unclear split", "Who was included, and was it equal or unequal?", "Split confusion"),
    ("Wrong people/details", "Missing participant or the wrong payer was selected.", "Data entry"),
    ("Amount mismatch", "The entered amount doesn’t match what was actually paid.", "Mismatch"),
    ("Paid outside app", "UPI/cash/bank transfer happened, but it wasn’t recorded in Splitwise.", "Record gap"),
    ("Partial payment confusion", "A partial payment was made but assumed to be fully settled.", "Status confusion"),
    ("No confirmation", "No one confirms the record looks right, so doubt remains.", "Trust gap"),
    ("Awkward follow-up", "The balance stays unresolved past 7 days because follow-up feels uncomfortable.", "Delay"),
    ("Duplicate or confusing entries", "The same expense is added twice or edited unclearly, so nobody trusts the final balance.", "Record noise"),
    ("Refund not tracked", "A refund/adjustment happened after the expense was added, but the record was never updated.", "Adjustment gap"),
    ("Group goes inactive", "After a trip/event, people stop checking the group and pending balances are forgotten.", "Drop-off"),
    ("No shared definition of settled", "One person thinks “paid” is enough, another expects the app record to be updated too.", "Expectation gap"),
    ("Late edits after adding", "The amount, participants, or split changes later, but not everyone notices the updated record.", "Edit drift"),
    ("Proxy payment confusion", "One person pays on behalf of another, making it unclear who actually owes and who should be marked settled.", "Proxy pay"),
    ("Missing receipt or context", "When asked later, no one remembers the exact bill details, so the split is hard to verify.", "Memory gap"),
    ("Multiple partial settlements", "The expense gets settled in chunks across cash/UPI, creating a messy trail and unclear remaining balance.", "Fragmented"),
]

friction_icons = [
    "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M8 7h8M8 12h8M8 17h5' stroke='#C94A4A' stroke-width='1.7' stroke-linecap='round'/></svg>",
    "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M16 11a2 2 0 1 0-2-2 2 2 0 0 0 2 2ZM8 11a2 2 0 1 0-2-2 2 2 0 0 0 2 2Z' stroke='#C94A4A' stroke-width='1.7'/><path d='M3 19c0-2.2 1.8-4 4-4h2' stroke='#F08A7A' stroke-width='1.7' stroke-linecap='round'/></svg>",
    "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M5 7h14M5 12h14M5 17h14' stroke='#C94A4A' stroke-width='1.7' stroke-linecap='round'/><path d='M8 5v14' stroke='#F08A7A' stroke-width='1.4'/></svg>",
    "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M4 7h16v10H4z' stroke='#C94A4A' stroke-width='1.7'/><path d='M8 15h3' stroke='#F08A7A' stroke-width='1.7' stroke-linecap='round'/></svg>",
    "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><circle cx='12' cy='12' r='8' stroke='#C94A4A' stroke-width='1.7'/><path d='M12 7v6l4 2' stroke='#F08A7A' stroke-width='1.7' stroke-linecap='round'/></svg>",
    "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M12 3 19 6v5c0 5-3.5 7.5-7 9-3.5-1.5-7-4-7-9V6l7-3Z' stroke='#C94A4A' stroke-width='1.7'/><path d='M9 12l2 2 4-5' stroke='#F08A7A' stroke-width='1.7' stroke-linecap='round'/></svg>",
    "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M12 7v5l3 2' stroke='#C94A4A' stroke-width='1.7' stroke-linecap='round'/><circle cx='12' cy='12' r='8' stroke='#F08A7A' stroke-width='1.7'/></svg>",
    "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M8 8h10v10H8z' stroke='#C94A4A' stroke-width='1.7'/><path d='M6 16H5a1 1 0 0 1-1-1V5h10a1 1 0 0 1 1 1v1' stroke='#F08A7A' stroke-width='1.7'/></svg>",
    "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M7 7h11l-3-3M17 17H6l3 3' stroke='#C94A4A' stroke-width='1.7' stroke-linecap='round' stroke-linejoin='round'/></svg>",
    "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M17 8h2v8h-2M5 8H3v8h2M7 8h10v8H7z' stroke='#C94A4A' stroke-width='1.7'/><path d='M10 11h4' stroke='#F08A7A' stroke-width='1.7' stroke-linecap='round'/></svg>",
    "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M12 21s-7-4.4-7-10a4 4 0 0 1 7-2 4 4 0 0 1 7 2c0 5.6-7 10-7 10Z' stroke='#C94A4A' stroke-width='1.7'/><path d='M9.5 11.5 11 13l3.5-4' stroke='#F08A7A' stroke-width='1.7' stroke-linecap='round'/></svg>",
    "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M4 7h11M4 12h7M4 17h5' stroke='#C94A4A' stroke-width='1.7' stroke-linecap='round'/><path d='m15 15 2 2 4-5' stroke='#F08A7A' stroke-width='1.7' stroke-linecap='round' stroke-linejoin='round'/></svg>",
    "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M7 10a2 2 0 1 0 0-4 2 2 0 0 0 0 4Zm10 0a2 2 0 1 0 0-4 2 2 0 0 0 0 4Z' stroke='#C94A4A' stroke-width='1.7'/><path d='M3 19c0-2.2 1.8-4 4-4m10 4c0-2.2-1.8-4-4-4M9 14h6' stroke='#F08A7A' stroke-width='1.7' stroke-linecap='round'/></svg>",
    "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M7 4h7l3 3v13H7z' stroke='#C94A4A' stroke-width='1.7' stroke-linejoin='round'/><path d='M14 4v3h3M9.5 14h5M9.5 17h3' stroke='#F08A7A' stroke-width='1.5' stroke-linecap='round'/></svg>",
    "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M5 7h14v4H5zM5 13h8v4H5zM16 13h3v4h-3z' stroke='#C94A4A' stroke-width='1.7' stroke-linejoin='round'/></svg>",
]

fr_html = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:6px 0 14px 0;">'
for i, ((title, desc, tag), icon) in enumerate(zip(frictions, friction_icons), start=1):
    fr_html += (
        "<div style=\"background:#FFFFFF;border:1px solid #F0DADA;border-radius:16px;padding:14px;box-shadow:0 2px 8px rgba(201,74,74,0.04);min-height:150px;\">"
        "<div style=\"display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:10px;\">"
        f"<div style=\"width:36px;height:36px;border-radius:10px;background:#FFF7F7;border:1px solid #F3DADA;display:flex;align-items:center;justify-content:center;\">{icon}</div>"
        f"<div style=\"font-size:10px;font-weight:800;color:#A03A3A;background:#FFF7F7;border:1px solid #F3DADA;border-radius:999px;padding:4px 8px;text-transform:uppercase;\">{tag}</div>"
        "</div>"
        f"<div style=\"font-size:11px;font-weight:800;color:#C94A4A;margin-bottom:4px;\">0{i}</div>"
        f"<div style=\"font-weight:800;color:#7A2E2E;font-size:14px;line-height:1.35;margin-bottom:6px;\">{title}</div>"
        f"<div style=\"color:#6A4A4A;font-size:12.5px;line-height:1.65;\">{desc}</div>"
        "</div>"
    )
fr_html += '</div>'
st.markdown(fr_html, unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">7-Day Settlement Lens</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:14px;">A practical lens for measuring whether shared expenses actually reach closure — not just whether they were added.</div>', unsafe_allow_html=True)

lens_html = """
<div style="background:linear-gradient(135deg,#EAF9F4 0%,#F6FFFC 100%);border:1px solid #BFE8D8;border-radius:18px;padding:18px;margin-bottom:12px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
  <div style="display:flex;align-items:flex-start;justify-content:space-between;gap:12px;flex-wrap:wrap;">
    <div style="flex:1;min-width:260px;">
      <div style="display:flex;align-items:center;gap:8px;margin-bottom:6px;"><div style="width:24px;height:24px;border-radius:8px;background:#E8F8F2;border:1px solid #CFEADF;display:flex;align-items:center;justify-content:center;flex:0 0 auto;"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><circle cx="12" cy="12" r="8" stroke="#127A63" stroke-width="1.8"/><circle cx="12" cy="12" r="3" stroke="#1CC29F" stroke-width="1.8"/><path d="M12 2v2M22 12h-2M12 22v-2M2 12h2" stroke="#127A63" stroke-width="1.6" stroke-linecap="round"/></svg></div><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.4px;">North-star metric</div></div>
      <div style="font-size:20px;line-height:1.45;font-weight:800;color:#127A63;max-width:860px;">"Increase % of shared expenses fully settled within 7 days of being added."</div>
    </div>
    <div style="background:#FFFFFF;border:1px solid #CFEADF;border-radius:14px;padding:10px 14px;min-width:140px;text-align:center;">
      <div style="font-size:28px;font-weight:900;color:#1CC29F;line-height:1;">7</div>
      <div style="font-size:11px;font-weight:700;color:#127A63;margin-top:4px;">day window</div>
    </div>
  </div>
  <div style="margin-top:14px;display:flex;gap:6px;align-items:center;flex-wrap:wrap;">
    <div style="flex:1;min-width:70px;background:#1CC29F;color:#fff;font-size:10px;font-weight:700;padding:7px 8px;border-radius:999px;text-align:center;">Day 1<br>Added</div>
    <div style="color:#7FB8A8;font-weight:700;">→</div>
    <div style="flex:1;min-width:70px;background:#BFE8D8;color:#127A63;font-size:10px;font-weight:700;padding:7px 8px;border-radius:999px;text-align:center;">Day 2-3<br>Clarify</div>
    <div style="color:#7FB8A8;font-weight:700;">→</div>
    <div style="flex:1;min-width:70px;background:#D7F1E8;color:#127A63;font-size:10px;font-weight:700;padding:7px 8px;border-radius:999px;text-align:center;">Day 4-6<br>Confirm</div>
    <div style="color:#7FB8A8;font-weight:700;">→</div>
    <div style="flex:1;min-width:70px;background:#127A63;color:#fff;font-size:10px;font-weight:700;padding:7px 8px;border-radius:999px;text-align:center;">Day 7<br>Settled</div>
  </div>
</div>

<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:0 0 14px 0;">
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;">
    <div style="width:40px;height:40px;border-radius:12px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;margin-bottom:10px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M20 7 9.5 17.5 4 12" stroke="#1CC29F" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>
    </div>
    <div style="font-weight:800;color:#127A63;font-size:14px;margin-bottom:6px;">What “fully settled” means</div>
    <div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">The amount, split, and payment status are clear and the balance is actually closed (not just assumed).</div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;">
    <div style="width:40px;height:40px;border-radius:12px;background:#FFF8F2;border:1px solid #F3DFC9;display:flex;align-items:center;justify-content:center;margin-bottom:10px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M12 8v5M12 16h.01" stroke="#D97745" stroke-width="1.8" stroke-linecap="round"/><path d="M10.3 4.5l-7 12A2 2 0 0 0 5 19.5h14a2 2 0 0 0 1.7-3l-7-12a2 2 0 0 0-3.4 0Z" stroke="#E6A06A" stroke-width="1.8"/></svg>
    </div>
    <div style="font-weight:800;color:#127A63;font-size:14px;margin-bottom:6px;">Where delays happen</div>
    <div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">Ambiguity in the split, missing confirmation, unrecorded outside payments, and no clear next step for the user.</div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;">
    <div style="width:40px;height:40px;border-radius:12px;background:#F7FAFF;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;margin-bottom:10px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none"><circle cx="12" cy="12" r="8" stroke="#1CC29F" stroke-width="1.7"/><path d="M12 7v5l3 2" stroke="#127A63" stroke-width="1.7" stroke-linecap="round"/></svg>
    </div>
    <div style="font-weight:800;color:#127A63;font-size:14px;margin-bottom:6px;">Why the first 7 days matter</div>
    <div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">The first 7 days are a useful window to catch confusion early before balances become stale and socially awkward.</div>
  </div>
</div>
"""
st.markdown(lens_html, unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">Public FAQ Highlights</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:14px;">Quick public-reference answers to common Splitwise questions (see sources for full/latest details).</div>', unsafe_allow_html=True)
faqs = [
    ("How do I settle up?", "Splitwise lets you record payments/settle up so balances reflect what was actually paid (see official product pages for details).", "https://www.splitwise.com/"),
    ("How do groups and balances work?", "Groups collect shared expenses and Splitwise calculates who owes whom over time across the group.", "https://www.splitwise.com/"),
    ("What is Splitwise Pro?", "Pro adds features like receipt scanning, itemization, charts/graphs, currency conversion, expense search, default splits, and an ad-free experience.", "https://www.splitwise.com/pro"),
    ("How do I add an expense and split it?", "You can add an expense with payer/participants and choose a split method (equal or other split options) based on the situation.", "https://www.splitwise.com/"),
    ("What does 'simplify debts' mean?", "Simplify debts reduces the number of payments needed in a group by restructuring who pays whom while keeping totals fair.", "https://www.splitwise.com/"),
    ("Can I use Splitwise for trips and shared households?", "Splitwise is positioned for trips, housemates, couples, friends, and other shared-cost scenarios.", "https://www.splitwise.com/"),
    ("How do receipts and itemization help?", "Receipt scanning and itemization (Pro) help break down complex bills so each person’s share is clearer.", "https://www.splitwise.com/pro"),
    ("What if someone paid outside the app?", "You can record a cash/UPI/bank transfer payment in Splitwise so balances stay accurate.", "https://www.splitwise.com/"),
    ("Does Splitwise support multiple currencies?", "Splitwise supports multi-currency use cases (especially useful for travel), and Pro includes currency conversion features.", "https://www.splitwise.com/pro"),
    ("Can I use Splitwise offline?", "Splitwise highlights offline use as part of its product experience; details may vary by platform/version (see official site).", "https://www.splitwise.com/"),
    ("What are fairness calculators?", "Splitwise’s About page mentions fairness calculators to help people split shared costs more fairly in specific situations.", "https://www.splitwise.com/about"),
    ("Can I track spending with charts and exports?", "Splitwise Pro includes charts/graphs and spending-related tools that help users understand balances and trends.", "https://www.splitwise.com/pro"),
    ("Is Splitwise free to use?", "Splitwise offers a free core experience and a paid Pro plan for advanced features (see official pages for current plan details).", "https://www.splitwise.com/pro"),
    ("What platforms does Splitwise support?", "Splitwise is available on web and mobile platforms (including Android and iOS), with signup/login via the official site.", "https://www.splitwise.com/"),
    ("Can Splitwise handle recurring expenses?", "Splitwise supports recurring/shared expense workflows used for ongoing household costs like rent and utilities.", "https://www.splitwise.com/"),
    ("How does Splitwise reduce awkwardness around money?", "Splitwise’s mission is to make it easier to share expenses fairly and reduce stress/awkwardness in friendships and groups.", "https://www.splitwise.com/about"),
    ("Where can I find official details and updates?", "Use Splitwise’s official website pages (Home, About, Pro) for the latest public product details.", "https://www.splitwise.com/about"),
]
for i, (q, a, link) in enumerate(faqs, start=1):
    st.markdown(f"""<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:12px;padding:12px 14px;margin-bottom:8px;">
<div style="display:flex;align-items:flex-start;justify-content:space-between;gap:10px;">
  <div style="font-weight:700;color:#127A63;font-size:14px;line-height:1.5;">{i}. {q}</div>
  <a href="{link}" target="_blank" style="color:#127A63;font-size:11px;font-weight:700;white-space:nowrap;text-decoration:none;border:1px solid #D7EFE7;border-radius:999px;padding:4px 8px;background:#F7FCFA;">Source</a>
</div>
<div style="color:#2F5E57;font-size:13px;line-height:1.65;margin-top:6px;">{a}</div>
</div>""", unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">Public Feature Notes</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:14px;">Public, source-backed notes from official Splitwise pages (verify on source for latest details).</div>', unsafe_allow_html=True)

feature_notes = [
    ("Splitwise Pro (overview)", "Receipt scanning, itemization, charts/graphs, currency conversion, expense search, default splits, and ad-free experience.", "https://www.splitwise.com/pro", "Pro page", "#E8F8F2"),
    ("Receipts & itemization", "Pro helps turn receipt photos into itemized splits — useful for restaurants/groceries and complex bills.", "https://www.splitwise.com/pro", "Pro page", "#F3FBF8"),
    ("Charts, search & controls", "Pro includes charts/graphs, expense search, and default split settings for better visibility and control.", "https://www.splitwise.com/pro", "Pro page", "#F7FAFF"),
    ("Currency conversion", "Pro supports currency conversion using current rates — helpful for trips across countries/currencies.", "https://www.splitwise.com/pro", "Pro page", "#FFFDF3"),
    ("Splitwise About (mission)", "Splitwise’s mission focuses on reducing stress around shared finances and helping people stay fair with each other.", "https://www.splitwise.com/about", "About page", "#FFFFFF"),
    ("Fairness calculators", "The About page highlights fairness calculators for situations where a simple equal split is not enough.", "https://www.splitwise.com/about", "About page", "#F7FCFA"),
    ("Splitwise Home (product positioning)", "Homepage messaging positions Splitwise for trips, housemates, couples, and everyday shared expenses.", "https://www.splitwise.com/", "Home page", "#F3FBF8"),
    ("Platforms & social proof", "The homepage shows platform availability and public testimonials/press-style social proof.", "https://www.splitwise.com/", "Home page", "#EAF9F4"),
    ("Ad-free & early access (Pro)", "Splitwise Pro highlights an ad-free experience and early access to new features.", "https://www.splitwise.com/pro", "Pro page", "#FFFFFF"),
    ("Default split settings", "Pro supports default splits for groups, useful when the same people split costs in a fixed ratio repeatedly.", "https://www.splitwise.com/pro", "Pro page", "#F7FCFA"),
    ("Balances and settle-up tracking", "Splitwise core product messaging emphasizes tracking balances and settling up with friends/roommates/travel groups.", "https://www.splitwise.com/", "Home page", "#FFFDF3"),
    ("Shared-finance stress reduction", "Splitwise About frames the product around fairness and reducing the stress of sharing money in relationships/groups.", "https://www.splitwise.com/about", "About page", "#F3FBF8"),
    ("Trips, housemates, couples use cases", "Splitwise positions the product for everyday shared-life scenarios like trips, shared housing, and partner expenses.", "https://www.splitwise.com/", "Home page", "#EAF9F4"),
    ("Organize and track group expenses", "Public homepage messaging highlights adding expenses easily, tracking balances, and organizing shared costs in one place.", "https://www.splitwise.com/", "Home page", "#FFFFFF"),
    ("Free core product with paid upgrade", "Splitwise presents a free core experience across platforms, with Pro as an optional paid upgrade for advanced features.", "https://www.splitwise.com/", "Home page", "#F7FAFF"),
]

notes_html = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin:6px 0 14px 0;">'
for title, desc, link, label, bg in feature_notes:
    notes_html += (
        f"<div style='background:{bg};border:1px solid #D7EFE7;border-radius:16px;padding:16px;min-height:170px;box-shadow:0 2px 8px rgba(18,122,99,0.04);'>"
        "<div style='display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:10px;'>"
        f"<div style='font-weight:800;color:#127A63;font-size:15px;line-height:1.3;'>{title}</div>"
        f"<a href='{link}' target='_blank' style='color:#127A63;font-size:11px;font-weight:700;white-space:nowrap;text-decoration:none;border:1px solid #D7EFE7;border-radius:999px;padding:4px 8px;background:#FFFFFF;'>Source</a>"
        "</div>"
        f"<div style='color:#2F5E57;font-size:12.5px;line-height:1.7;margin-bottom:12px;'>{desc}</div>"
        f"<div style='display:inline-block;font-size:10px;font-weight:800;color:#127A63;background:#FFFFFF;border:1px solid #D7EFE7;border-radius:999px;padding:4px 9px;text-transform:uppercase;letter-spacing:0.3px;'>{label}</div>"
        "</div>"
    )
notes_html += '</div>'
st.markdown(notes_html, unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">Press / Social Proof (Public)</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:14px;">Public quotes and mentions visible on Splitwise’s homepage (sourced).</div>', unsafe_allow_html=True)

proof_items = [
    ("Financial Times", "“Fundamental” for tracking finances. As good as WhatsApp for containing awkwardness.", "Press mention", "https://www.splitwise.com/"),
    ("NY Times", "Makes it easy to split everything from your dinner bill to rent.", "Press mention", "https://www.splitwise.com/"),
    ("Business Insider", "I never fight with roommates over bills because of this genius expense-splitting app", "Press mention", "https://www.splitwise.com/"),
    ("iOS user (homepage)", "Life hack for group trips. Amazing tool to use when traveling with friends! Makes life so easy!!", "User quote", "https://www.splitwise.com/"),
    ("Android user (homepage)", "So amazing to have this app manage balances and help keep money out of relationships. love it!", "User quote", "https://www.splitwise.com/"),
    ("iOS user (homepage)", "I use it everyday. I use it for trips, roommates, loans. I love splitwise.", "User quote", "https://www.splitwise.com/"),
    ("Splitwise homepage positioning", "Less stress when sharing expenses on trips, with housemates, with your partner, and with anyone.", "Public positioning", "https://www.splitwise.com/"),
    ("Splitwise homepage CTA", "Keep track of your shared expenses and balances with housemates, trips, groups, friends, and family.", "Public positioning", "https://www.splitwise.com/"),
    ("Platform availability (homepage)", "Free for iPhone, Android, and web.", "Product fact", "https://www.splitwise.com/"),
    ("Core use cases (homepage)", "Track balances, organize expenses, add expenses easily, and pay friends back.", "Product fact", "https://www.splitwise.com/"),
]

proof_html = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin:6px 0 10px 0;">'
for source_name, quote, kind, link in proof_items:
    proof_html += (
        "<div style='background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;min-height:170px;box-shadow:0 2px 8px rgba(18,122,99,0.04);'>"
        "<div style='display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:10px;'>"
        f"<div style='font-size:10px;font-weight:800;color:#127A63;background:#E8F8F2;border:1px solid #D7EFE7;border-radius:999px;padding:4px 9px;text-transform:uppercase;'>{kind}</div>"
        f"<a href='{link}' target='_blank' style='color:#127A63;font-size:11px;font-weight:700;text-decoration:none;'>Source</a>"
        "</div>"
        f"<div style='color:#2F5E57;font-size:13px;line-height:1.75;margin-bottom:12px;'>{quote}</div>"
        f"<div style='font-weight:700;color:#127A63;font-size:12px;'>— {source_name}</div>"
        "</div>"
    )
proof_html += '</div>'
proof_html += '''<div style="margin:0 0 10px 0;padding:14px 16px;background:#F7FCFA;border:1px solid #D7EFE7;border-radius:14px;">
<div style="font-weight:800;color:#127A63;font-size:14px;margin-bottom:8px;">Themes visible in public homepage proof</div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:8px;">
  <div style="background:#FFFFFF;border:1px solid #E6F3EE;border-radius:10px;padding:10px 12px;color:#2F5E57;font-size:12.5px;line-height:1.6;"><b style="color:#127A63;">Less awkwardness</b><br>Money conversations feel less tense in relationships/groups.</div>
  <div style="background:#FFFFFF;border:1px solid #E6F3EE;border-radius:10px;padding:10px 12px;color:#2F5E57;font-size:12.5px;line-height:1.6;"><b style="color:#127A63;">Everyday usefulness</b><br>Used for trips, roommates, loans, dinners, and routine shared costs.</div>
  <div style="background:#FFFFFF;border:1px solid #E6F3EE;border-radius:10px;padding:10px 12px;color:#2F5E57;font-size:12.5px;line-height:1.6;"><b style="color:#127A63;">Trust in balances</b><br>Users value clear tracking of who owes what.</div>
</div></div>'''
proof_html += '''<div style="margin:0 0 10px 0;padding:14px 16px;background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;">
<div style="font-weight:800;color:#127A63;font-size:14px;margin-bottom:8px;">How to use this proof in the Settle Smart (safely)</div>
<div style="color:#2F5E57;font-size:12.5px;line-height:1.75;">
• Use only public homepage excerpts/mentions and keep source attribution.<br>
• Treat social proof as context, not as user research evidence.<br>
• Do not add private reviews, logged-in content, or unverifiable claims.<br>
• Connect proof themes to the 7-day settlement problem (clarity, trust, follow-through) when relevant.
</div></div>'''
proof_html += "<div style='margin:0 0 14px 0;padding:10px 12px;background:#F7FCFA;border:1px dashed #BFE8D8;border-radius:10px;color:#5F7C76;font-size:11.5px;line-height:1.6;'>Source: public testimonials/mentions displayed on <a href='https://www.splitwise.com/' target='_blank' style='color:#127A63;'>splitwise.com</a> homepage. Quotes shown as public homepage excerpts.</div>"
st.markdown(proof_html, unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">Splitwise vs Settle Smart (Expanded)</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:14px;">A clear boundary: Splitwise tracks and splits expenses; Settle Smart helps the user resolve ambiguity and plan settlement.</div>', unsafe_allow_html=True)

cmp_rows = [
    ("Primary job", "Track shared expenses, balances, and settlements.", "Help the user resolve ambiguity and plan settlement for an expense case."),
    ("Main input", "Structured expense entries and payments.", "Messy notes + structured context (user-provided only)."),
    ("Handles ambiguity", "Limited; depends on users entering/correcting records.", "Detects ambiguity, asks for confirmation, labels assumptions."),
    ("Output", "Balances, history, settle-up records.", "Plain-language summary, trust checks, 7-day checklist, manual-copy drafts."),
    ("Money movement", "Supports payment/settle-up flows (product context).", "Does not move money or hold payment credentials."),
    ("Contacts others", "Product communications may exist in-app/product context.", "Does not contact anyone on the user's behalf."),
    ("Project boundary", "Context product being improved around.", "AI-native MVP layer focused on 7-day settlement clarity."),
]

cmp_html = """
<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:0 0 12px 0;">
  <div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:16px;padding:14px 16px;">
    <div style="font-size:11px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.4px;margin-bottom:4px;">Product context</div>
    <div style="font-size:20px;font-weight:900;color:#127A63;">Splitwise</div>
    <div style="color:#2F5E57;font-size:12.5px;line-height:1.6;margin-top:4px;">Tracks shared expenses and balances.</div>
  </div>
  <div style="background:#EAF9F4;border:1px solid #BFE8D8;border-radius:16px;padding:14px 16px;">
    <div style="font-size:11px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.4px;margin-bottom:4px;">AI-native MVP</div>
    <div style="font-size:20px;font-weight:900;color:#127A63;">Settle Smart</div>
    <div style="color:#2F5E57;font-size:12.5px;line-height:1.6;margin-top:4px;">Guides the user to clarity and 7-day closure.</div>
  </div>
</div>
<div style="display:flex;flex-direction:column;gap:10px;margin:0 0 14px 0;">
"""
for dim, sw, ss in cmp_rows:
    cmp_html += f"""
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:14px;box-shadow:0 2px 8px rgba(18,122,99,0.03);">
    <div style="display:inline-block;font-size:10px;font-weight:800;color:#127A63;background:#F3FBF8;border:1px solid #D7EFE7;border-radius:999px;padding:4px 10px;margin-bottom:10px;text-transform:uppercase;letter-spacing:0.3px;">{dim}</div>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px;">
      <div style="background:#FBFEFD;border:1px solid #E8F3EF;border-radius:12px;padding:12px;">
        <div style="font-size:11px;font-weight:800;color:#5F7C76;margin-bottom:5px;">Splitwise</div>
        <div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">{sw}</div>
      </div>
      <div style="background:#F3FBF8;border:1px solid #D7EFE7;border-radius:12px;padding:12px;">
        <div style="font-size:11px;font-weight:800;color:#127A63;margin-bottom:5px;">Settle Smart</div>
        <div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">{ss}</div>
      </div>
    </div>
  </div>"""
cmp_html += "</div>"
st.markdown(cmp_html, unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">Where Splitwise Ends and Settle Smart Starts</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:14px;">The handoff point: Splitwise captures the expense record; Settle Smart steps in when the case is still unclear or not fully settled.</div>', unsafe_allow_html=True)

handoff_html = """
<div style="background:#F7FCFA;border:1px solid #D7EFE7;border-radius:18px;padding:16px;margin-bottom:12px;">
  <div style="display:flex;gap:10px;flex-wrap:wrap;align-items:stretch;">
    <div style="flex:1;min-width:240px;background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;">
      <div style="font-size:11px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.3px;margin-bottom:6px;">Splitwise handles</div>
      <div style="font-weight:800;color:#127A63;margin-bottom:8px;font-size:16px;">Record & calculate</div>
      <div style="color:#2F5E57;font-size:13px;line-height:1.75;">
        - Add expenses and groups<br>
        - Split by equal/unequal/shares/percent<br>
        - Show balances and who owes whom<br>
        - Record payments / settle-up entries
      </div>
    </div>
    <div style="flex:0 0 42px;display:flex;align-items:center;justify-content:center;color:#1CC29F;font-size:24px;font-weight:800;">&#8594;</div>
    <div style="flex:1;min-width:240px;background:#FFFDF3;border:1px solid #EFE7C8;border-radius:14px;padding:16px;">
      <div style="font-size:11px;font-weight:800;color:#8A7A3A;text-transform:uppercase;letter-spacing:0.3px;margin-bottom:6px;">Gap / ambiguity</div>
      <div style="font-weight:800;color:#6A5A1F;margin-bottom:8px;font-size:16px;">Still not truly settled</div>
      <div style="color:#5A4F1F;font-size:13px;line-height:1.75;">
        - Split is unclear or disputed<br>
        - Payment happened outside app but not recorded<br>
        - Amount/participant mismatch<br>
        - "I thought it was settled" but no confirmation
      </div>
    </div>
    <div style="flex:0 0 42px;display:flex;align-items:center;justify-content:center;color:#1CC29F;font-size:24px;font-weight:800;">&#8594;</div>
    <div style="flex:1;min-width:240px;background:#EAF9F4;border:1px solid #BFE8D8;border-radius:14px;padding:16px;">
      <div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.3px;margin-bottom:6px;">Settle Smart helps</div>
      <div style="font-weight:800;color:#127A63;margin-bottom:8px;font-size:16px;">Clarify & close</div>
      <div style="color:#2F5E57;font-size:13px;line-height:1.75;">
        - Structure messy details into a case<br>
        - Detect blockers and missing info<br>
        - Give user-only next steps + 7-day checklist<br>
        - Prepare manual-copy drafts (no auto-send)
      </div>
    </div>
  </div>
</div>

<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:0 0 14px 0;">
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;">
    <div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Handoff example 1</div>
    <div style="color:#2F5E57;font-size:12.5px;line-height:1.7;"><b>Splitwise:</b> expense added. <b>Gap:</b> one person paid via UPI outside app. <b>Settle Smart:</b> flags missing record and gives a user-only update step.</div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;">
    <div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Handoff example 2</div>
    <div style="color:#2F5E57;font-size:12.5px;line-height:1.7;"><b>Splitwise:</b> equal split saved. <b>Gap:</b> participants disagree on shares. <b>Settle Smart:</b> highlights ambiguity and asks for confirmation before closure.</div>
  </div>
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:14px;">
    <div style="font-weight:800;color:#127A63;font-size:13px;margin-bottom:6px;">Handoff example 3</div>
    <div style="color:#2F5E57;font-size:12.5px;line-height:1.7;"><b>Splitwise:</b> balance still open. <b>Gap:</b> no clear next step after 3 days. <b>Settle Smart:</b> creates a 7-day personal checklist to reach settlement.</div>
  </div>
</div>

<div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:14px;padding:16px;margin:0 0 14px 0;">
  <div style="font-weight:800;color:#127A63;font-size:14px;margin-bottom:8px;">Signals that a case should move from Splitwise tracking to Settle Smart</div>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:8px;">
    <div style="background:#F7FCFA;border:1px solid #E6F3EE;border-radius:10px;padding:10px 12px;color:#2F5E57;font-size:12.5px;line-height:1.6;">Balance is open but someone says "I already paid."</div>
    <div style="background:#F7FCFA;border:1px solid #E6F3EE;border-radius:10px;padding:10px 12px;color:#2F5E57;font-size:12.5px;line-height:1.6;">Split math or participants are disputed.</div>
    <div style="background:#F7FCFA;border:1px solid #E6F3EE;border-radius:10px;padding:10px 12px;color:#2F5E57;font-size:12.5px;line-height:1.6;">Expense is older than a few days with no confirmation.</div>
    <div style="background:#F7FCFA;border:1px solid #E6F3EE;border-radius:10px;padding:10px 12px;color:#2F5E57;font-size:12.5px;line-height:1.6;">User knows the next action but does not have a clear checklist.</div>
  </div>
  <div style="margin-top:10px;padding:10px 12px;background:#FFF8F7;border:1px solid #F2D8D6;border-radius:10px;color:#7A2E2E;font-size:12px;line-height:1.65;">
    <b>Boundary:</b> Settle Smart does not replace Splitwise, move money, or contact anyone. It supports the user's decision and closure workflow.
  </div>
</div>
"""
st.markdown(handoff_html, unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">Problem-to-Feature Mapping</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:14px;">Each real settlement problem maps to a specific Settle Smart capability.</div>', unsafe_allow_html=True)

mapping = [
    ("Messy expense details", "Messy-notes parsing + structured extraction", "Input clarity"),
    ("Math doesn't add up", "Consistency checks and no-guessing assumptions", "Validation"),
    ("Paid outside app but not reflected", "Ambiguity detection + record-update next action", "Record sync"),
    ("No clear next step", "7-day personal checklist (user-only actions)", "Action plan"),
    ("Unsure if safe to mark settled", "Trust checks + plain-language summary", "Trust"),
    ("Need to message/confirm manually", "Manual-copy draft (no auto-send)", "Communication"),
    ("Details scattered across chats/notes", "Single structured case view with plain-language summary", "Context"),
    ("Not sure who confirmed what", "Missing-info questions + explicit assumptions/confirmation prompts", "Clarity"),
    ("Case goes stale over several days", "7-day tracker with user-controlled status updates", "Follow-through"),
    ("Risk of settling the wrong amount", "No-guessing guardrails + consistency checks before closure", "Safety"),
    ("Partial payment creates confusion", "Plain-language status summary + checklist for remaining user actions", "Status clarity"),
    ("Refund/adjustment changes the amount", "Re-check consistency and update the case before marking settled", "Correction"),
    ("Hard to explain what's pending", "Manual-copy draft + clear blocker summary for the user to share", "Communication"),
    ("Not sure what is blocking closure", "Blocker detection that separates ready/needs review/blocked states", "Diagnosis"),
]

map_html = '<div style="display:flex;flex-direction:column;gap:12px;margin:6px 0 14px 0;">'
for i, (prob, feat, tag) in enumerate(mapping, start=1):
    map_html += f"""
    <div style="background:#FFFFFF;border:1px solid #E7EFED;border-radius:18px;padding:14px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
      <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:12px;flex-wrap:wrap;">
        <div style="display:flex;align-items:center;gap:10px;">
          <div style="width:30px;height:30px;border-radius:999px;background:#F3FBF8;border:1px solid #D7EFE7;color:#127A63;font-size:12px;font-weight:800;display:flex;align-items:center;justify-content:center;">{i:02d}</div>
          <div style="font-size:12px;color:#5F7C76;font-weight:700;">Settlement mapping</div>
        </div>
        <div style="font-size:10px;font-weight:800;color:#127A63;background:#F3FBF8;border:1px solid #D7EFE7;border-radius:999px;padding:5px 10px;text-transform:uppercase;letter-spacing:0.3px;">{tag}</div>
      </div>
      <div style="display:grid;grid-template-columns:minmax(220px,1fr) 56px minmax(220px,1fr);gap:10px;align-items:stretch;">
        <div style="background:linear-gradient(180deg,#FFF8F7 0%,#FFF3F2 100%);border:1px solid #F2D8D6;border-radius:14px;padding:14px;">
          <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;">
            <div style="width:28px;height:28px;border-radius:8px;background:#FFFFFF;border:1px solid #F2D8D6;display:flex;align-items:center;justify-content:center;">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none"><path d="M12 8v5M12 16h.01" stroke="#C94A4A" stroke-width="1.8" stroke-linecap="round"/><path d="M10.3 4.5l-7 12A2 2 0 0 0 5 19.5h14a2 2 0 0 0 1.7-3l-7-12a2 2 0 0 0-3.4 0Z" stroke="#E07A7A" stroke-width="1.8"/></svg>
            </div>
            <div style="font-size:11px;font-weight:800;color:#B44A4A;text-transform:uppercase;letter-spacing:0.35px;">Problem</div>
          </div>
          <div style="color:#7A2E2E;font-size:14px;line-height:1.65;font-weight:700;">{prob}</div>
        </div>
        <div style="display:flex;align-items:center;justify-content:center;">
          <div style="width:42px;height:42px;border-radius:999px;background:#F3FBF8;border:1px solid #D7EFE7;color:#1CC29F;display:flex;align-items:center;justify-content:center;font-size:20px;font-weight:800;box-shadow:0 2px 6px rgba(18,122,99,0.06);">&#8594;</div>
        </div>
        <div style="background:linear-gradient(180deg,#F4FBF8 0%,#ECF9F3 100%);border:1px solid #CFEADF;border-radius:14px;padding:14px;">
          <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;">
            <div style="width:28px;height:28px;border-radius:8px;background:#FFFFFF;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none"><path d="M20 7 9.5 17.5 4 12" stroke="#1CC29F" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>
            </div>
            <div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;">Settle Smart</div>
          </div>
          <div style="color:#245B52;font-size:14px;line-height:1.65;font-weight:700;">{feat}</div>
        </div>
      </div>
    </div>"""
map_html += '</div>'
st.markdown(map_html, unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">Mini Glossary (Expandable)</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:14px;">Quick definitions for common Splitwise/settlement terms used across this page.</div>', unsafe_allow_html=True)

glossary = [
    ("IOU", "A record that one person owes another person money.", "Friend A paid for lunch, so you owe Friend A your share."),
    ("Settle up", "Clear a balance fully or partially so the owed amount is resolved.", "You send your share and the balance becomes zero."),
    ("Simplify debts", "Reduce the number of payments in a group by netting balances.", "Instead of A paying B and B paying C, A pays C directly."),
    ("Recurring expense", "A repeating shared cost like rent, utilities, or subscriptions.", "Monthly Wi-Fi bill split among flatmates."),
    ("Itemization", "Breaking a bill into individual items so each person pays for what they had.", "Restaurant bill split by dishes ordered."),
    ("Balance", "The net amount someone owes or is owed after expenses are calculated.", "You owe Rs 250 overall across the group."),
    ("Payer", "The person who paid the bill or fronted the money.", "Friend B paid the cab fare for everyone."),
    ("Participant", "A person included in the expense split.", "Four flatmates are participants in the electricity bill."),
    ("Outside payment", "A payment made via cash/UPI/bank transfer outside the app record flow.", "You paid your share by UPI but forgot to record it."),
    ("Partial payment", "Only part of the owed amount has been paid so far.", "You owed Rs 500 but paid Rs 200 first."),
    ("Confirmation", "A clear check that everyone agrees the amount/split/payment is correct.", "Both people agree the UPI payment was received and recorded."),
    ("Blocker", "A missing detail or mismatch that prevents safe settlement.", "The split is unclear, so the expense cannot be marked settled yet."),
    ("Shared expense", "A cost that should be split across more than one person.", "A dinner bill paid by one person for the group."),
    ("Record payment", "Logging that money was paid so balances reflect reality.", "Recording a UPI transfer after someone pays their share."),
    ("Unclear split", "A case where participants/shares/amounts are not fully agreed.", "Two people think the cab was split equally, one thinks differently."),
    ("Settlement window", "The time period used to track closure (this project uses 7 days).", "An expense added on Monday should be fully settled by next Monday."),
]

gloss_html = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:12px;margin:6px 0 14px 0;">'
for i, (term, meaning, example) in enumerate(glossary, start=1):
    gloss_html += f"""
    <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);min-height:170px;">
      <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:10px;">
        <div style="display:flex;align-items:center;gap:10px;">
          <div style="width:30px;height:30px;border-radius:999px;background:#E8F8F2;border:1px solid #D7EFE7;color:#127A63;font-size:11px;font-weight:800;display:flex;align-items:center;justify-content:center;">{i:02d}</div>
          <div style="font-weight:800;color:#127A63;font-size:16px;line-height:1.2;">{term}</div>
        </div>
        <div style="font-size:10px;font-weight:800;color:#127A63;background:#F7FCFA;border:1px solid #D7EFE7;border-radius:999px;padding:4px 9px;text-transform:uppercase;letter-spacing:0.3px;">Term</div>
      </div>
      <div style="margin-bottom:10px;">
        <div style="font-size:10px;font-weight:800;color:#5F7C76;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:4px;">Meaning</div>
        <div style="color:#2F5E57;font-size:13px;line-height:1.7;">{meaning}</div>
      </div>
      <div style="background:#F7FCFA;border:1px solid #E6F3EE;border-radius:10px;padding:10px 12px;">
        <div style="font-size:10px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.35px;margin-bottom:4px;">Example</div>
        <div style="color:#4F6F69;font-size:12px;line-height:1.65;">{example}</div>
      </div>
    </div>"""
gloss_html += '</div>'
st.markdown(gloss_html, unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">Good Expense Record Checklist</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:14px;">A quick quality check before marking a shared expense as settled.</div>', unsafe_allow_html=True)

check_groups = [
    ("Basics", "Get the core record right", "#E8F8F2", "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M7 3h8l4 4v14H7z' stroke='#1CC29F' stroke-width='1.7'/><path d='M9 12h6M9 16h4' stroke='#127A63' stroke-width='1.6' stroke-linecap='round'/></svg>", [
        "Amount is correct and matches the actual bill/payment.",
        "Date/context is noted so the expense is recognizable.",
        "Expense title/note makes the charge easy to identify later.",
        "Currency is correct (especially for travel/multi-currency cases).",
        "No duplicate entry exists for the same expense/payment.",
        "Category/purpose is clear (food, cab, rent, utilities, etc.).",
        "Total matches the receipt/bill total before splitting.",
        "The place/event name is included when multiple similar expenses exist.",
        "Any tax/tip/fee is included or explained so totals don't confuse people.",
        "The expense date is close to the actual spend date (not guessed much later).",
    ]),
    ("People & Split", "Make the split unambiguous", "#F7FAFF", "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M16 11a2 2 0 1 0-2-2 2 2 0 0 0 2 2ZM8 11a2 2 0 1 0-2-2 2 2 0 0 0 2 2Z' stroke='#127A63' stroke-width='1.7'/><path d='M3 19c0-2.2 1.8-4 4-4h2c2.2 0 4 1.8 4 4M13 15h2c2.2 0 4 1.8 4 4' stroke='#1CC29F' stroke-width='1.7' stroke-linecap='round'/></svg>", [
        "Payer is selected correctly.",
        "All participants are included (and only the right people).",
        "Split rule is clear (equal/unequal/percent/shares).",
        "Shared items vs personal items are separated before splitting.",
        "If plans changed, the split was updated before settlement.",
        "The person who owes and the person who is owed are both clear.",
        "Each person's share amount looks reasonable and adds up to the total.",
        "People who didn't join/consume are excluded from that expense.",
        "For unequal splits, the reason is noted (extra item, larger room, etc.).",
        "If multiple people paid, each contribution is recorded clearly.",
    ]),
    ("Settlement & Closure", "Confirm it's truly settled", "#FFFDF3", "<svg width='18' height='18' viewBox='0 0 24 24' fill='none'><path d='M20 7 9.5 17.5 4 12' stroke='#1CC29F' stroke-width='1.9' stroke-linecap='round' stroke-linejoin='round'/></svg>", [
        "Any outside payment (UPI/cash/bank) is recorded.",
        "If a payment was made in cash/UPI, the record notes that it was paid outside the app.",
        "Partial payments or refunds are reflected clearly.",
        "Any refund/adjustment is added as a follow-up update (not left informal).",
        "Settlement status is updated promptly after payment is made.",
        "Everyone relevant has enough context to confirm it's settled.",
        "The final balance is checked before marking the expense as settled.",
        "For group trips/events, totals are reviewed before closing the group.",
        "The expense is reviewed within 7 days so confusion does not become stale.",
    ]),
]

cols = st.columns(3)
for col, (title, subtitle, bg, icon, items) in zip(cols, check_groups):
    with col:
        items_html = "".join([
            f"""<div style='display:flex;gap:10px;align-items:flex-start;padding:9px 0;border-bottom:1px dashed #E6F1EE;'>
  <div style='width:20px;height:20px;border-radius:999px;background:#FFFFFF;border:1.5px solid #9ACFC0;display:flex;align-items:center;justify-content:center;flex:0 0 20px;margin-top:1px;'>
    <svg width='10' height='10' viewBox='0 0 24 24' fill='none'><path d='M20 7 9.5 17.5 4 12' stroke='#1CC29F' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'/></svg>
  </div>
  <div style='color:#2F5E57;font-size:12.5px;line-height:1.65;'>{item}</div>
</div>""" for item in items
        ])
        st.markdown(f"""<div style='background:{bg};border:1px solid #D7EFE7;border-radius:18px;padding:16px;min-height:500px;box-shadow:0 2px 8px rgba(18,122,99,0.04);'>
<div style='display:flex;align-items:flex-start;justify-content:space-between;gap:10px;margin-bottom:12px;'>
  <div style='display:flex;align-items:flex-start;gap:10px;'>
    <div style='width:38px;height:38px;border-radius:12px;background:#FFFFFF;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 38px;'>{icon}</div>
    <div>
      <div style='font-weight:800;color:#127A63;font-size:15px;line-height:1.2;'>{title}</div>
      <div style='font-size:11px;color:#5F7C76;margin-top:3px;line-height:1.5;'>{subtitle}</div>
    </div>
  </div>
  <div style='font-size:10px;font-weight:800;color:#127A63;background:#FFFFFF;border:1px solid #D7EFE7;border-radius:999px;padding:4px 8px;white-space:nowrap;'>{len(items)} checks</div>
</div>
{items_html}
</div>""", unsafe_allow_html=True)

st.markdown("<div style='margin:10px 0 14px 0;padding:12px 14px;background:#F7FCFA;border:1px dashed #BFE8D8;border-radius:12px;color:#4F6F69;font-size:12px;line-height:1.7;'><span style='font-weight:700;color:#127A63;'>Tip:</span> If any check is unclear, treat the expense as <b>needs review</b> (not fully settled) until the record is confirmed.</div>", unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">Sample Scenarios (India)</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:14px;">Realistic India-style cases where shared expenses become hard to settle within 7 days.</div>', unsafe_allow_html=True)

scenarios = [
    ("Goa trip", "Multiple people paid for cabs, food, and stay. One UPI payment happened outside the app and was never recorded; balances look wrong.", "Outside-app payment"),
    ("Flat electricity bill", "Monthly bill is split but one roommate paid their share in cash and others still see an open balance.", "Record not updated"),
    ("Office lunch", "One person paid the full amount. Split was meant to be unequal, but it was added as equal and nobody confirms the fix.", "Wrong split"),
    ("Wedding shopping", "Friends bought items across shops; receipts and shares are messy, so the group delays settling for over a week.", "Messy details"),
    ("Weekend cab pool", "Friends split cab rides across a weekend, but one ride was added twice and nobody notices until settlement time.", "Duplicate entry"),
    ("Society maintenance collection", "A flatmate collects maintenance contributions in mixed UPI/cash payments and the record doesn't match who actually paid.", "Mixed payments"),
    ("Birthday dinner + gift", "Dinner was split equally, but the gift was meant to be split only among close friends; the mixed split causes confusion.", "Mixed split rule"),
    ("Cricket match tickets", "One person booked tickets for everyone, another paid for snacks later, and partial repayments leave balances unclear.", "Partial repayments"),
    ("PG groceries & essentials", "Roommates buy groceries on different days; some items are shared and some personal, but the split is entered as fully equal.", "Personal vs shared"),
    ("Office team offsite", "Hotel, food, and transport are paid by different people; one reimbursement is done in cash and never recorded.", "Multi-payer"),
    ("Festival group order", "A bulk sweets/gift order is placed for a group, but one person drops out after ordering and the final shares are never updated.", "Plan changed"),
    ("Airport ride sharing", "A late-night airport cab is split among colleagues, but the person who paid waits days because no one confirms the final amount.", "No confirmation"),
    ("Roommate move-in setup", "New flatmates buy furniture and supplies together; one person returns an item later, but the refund never gets adjusted in records.", "Refund not updated"),
    ("College fest expenses", "Students pool money for passes and food stalls; multiple small UPI payments create confusion about who still owes.", "Micro-payments"),
    ("Family trip fuel & tolls", "Different family members pay for fuel/tolls during a road trip and forget to log entries, so settlement drags on after the trip.", "Missing entries"),
    ("Concert night out", "Tickets, parking, and snacks are paid by different friends; partial repayments happen but no one marks what is fully settled.", "Unclear closure"),
]

sc_html = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:12px;margin:6px 0 14px 0;">'
for i, (title, desc, tag) in enumerate(scenarios, start=1):
    sc_html += f"""
    <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);min-height:170px;">
      <div style="display:flex;align-items:flex-start;justify-content:space-between;gap:10px;margin-bottom:10px;">
        <div style="display:flex;align-items:center;gap:10px;">
          <div style="width:30px;height:30px;border-radius:999px;background:#E8F8F2;border:1px solid #D7EFE7;color:#127A63;font-size:11px;font-weight:800;display:flex;align-items:center;justify-content:center;flex:0 0 30px;">{i:02d}</div>
          <div style="font-weight:800;color:#127A63;font-size:15px;line-height:1.3;">{title}</div>
        </div>
      </div>
      <div style="display:inline-block;margin-bottom:10px;font-size:10px;font-weight:800;color:#A35A1F;background:#FFF8F2;border:1px solid #F3DFC9;border-radius:999px;padding:4px 9px;text-transform:uppercase;letter-spacing:0.3px;">{tag}</div>
      <div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">{desc}</div>
    </div>"""
sc_html += '</div>'
st.markdown(sc_html, unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">Visual Gallery / Screenshot Annotations</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:14px;">What each Splitwise screen in the gallery above is used for.</div>', unsafe_allow_html=True)

ann = [
    ("Groups tab", "Shows group balances at a glance so users can spot what is still owed.", "Overview"),
    ("Group details", "Shows expense history and running balances inside a specific group.", "Context"),
    ("Add expense", "Captures amount, payer, and split details — the source of most clarity issues.", "Input"),
    ("Record payment", "Used to mark a payment as settled/recorded so balances update.", "Closure"),
    ("Friends tab", "Shows person-to-person balances outside a single group context.", "Balances"),
]

ann_html = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:6px 0 14px 0;">'
for i, (name, desc, tag) in enumerate(ann, start=1):
    ann_html += f"""
    <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;box-shadow:0 2px 8px rgba(18,122,99,0.04);min-height:150px;">
      <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:10px;">
        <div style="width:30px;height:30px;border-radius:999px;background:#E8F8F2;border:1px solid #D7EFE7;color:#127A63;font-size:11px;font-weight:800;display:flex;align-items:center;justify-content:center;">{i:02d}</div>
        <div style="font-size:10px;font-weight:800;color:#127A63;background:#F7FCFA;border:1px solid #D7EFE7;border-radius:999px;padding:4px 9px;text-transform:uppercase;letter-spacing:0.3px;">{tag}</div>
      </div>
      <div style="font-weight:800;color:#127A63;font-size:15px;line-height:1.3;margin-bottom:6px;">{name}</div>
      <div style="color:#2F5E57;font-size:12.5px;line-height:1.7;">{desc}</div>
    </div>"""
ann_html += '</div>'
st.markdown(ann_html, unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">Privacy & Data-Safety Note (Project-Specific)</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:14px;">Project guardrails for privacy, data safety, and responsible AI use.</div>', unsafe_allow_html=True)

privacy_groups = [
    ("Data & Privacy Boundaries", "#FFF8F7", "#8A1F1F", [
        "No UPI IDs, bank details, payment screenshots, phone numbers, or real names of people in respondents' groups are collected in project artifacts.",
        "No payment credentials are collected, stored, or requested by the MVP.",
        "User-controlled input: users should avoid entering sensitive personal/payment details; the app is designed for role labels/sample context.",
        "Prototype and research materials avoid real account data and use safe sample scenarios.",
    ]),
    ("AI & User Control", "#F7FAFF", "#3A6EA5", [
        "AI outputs are shown for user review; the user decides what to verify, edit, or copy manually.",
        "AI transparency: AI may make mistakes, so outputs are presented for user verification (not final truth).",
        "No contact/outreach: the MVP does not message, remind, or notify other people in the group.",
        "No behavioral tracking of others: no tracking of who owes money or their payment behavior; only the user's own case input is analyzed.",
    ]),
    ("Scope & Artifact Hygiene", "#FFFDF3", "#6A5A1F", [
        "Only public sources are used for research/context; no logged-in scraping or app scraping.",
        "Evidence/log artifacts should be anonymized before sharing (remove names, contacts, IDs, and sensitive payment details).",
        "Artifact hygiene: screenshots, logs, and evidence files should be reviewed to remove accidental identifiers before upload.",
        "Scope boundary: no UPI/payment flow integration, no money movement, and no payment status collection from external systems.",
        "Settle Smart demos use role labels only (Me / Friend A / Friend B) and user-provided sample inputs.",
    ]),
]

cols = st.columns(3)
for col, (title, bg, accent, items) in zip(cols, privacy_groups):
    with col:
        items_html = "".join([f"<div style='display:flex;gap:10px;align-items:flex-start;padding:8px 0;border-bottom:1px dashed #ECDDDD;'><div style='width:8px;height:8px;border-radius:999px;background:{accent};flex:0 0 8px;margin-top:7px;'></div><div style='color:#5A3A3A;font-size:12.5px;line-height:1.7;'>{it}</div></div>" for it in items])
        st.markdown(f"""<div style='background:{bg};border:1px solid #F2D8D6;border-radius:16px;padding:16px;min-height:420px;box-shadow:0 2px 8px rgba(18,122,99,0.03);'>
<div style='display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:10px;'>
  <div style='font-weight:800;color:{accent};font-size:15px;line-height:1.3;'>{title}</div>
  <div style='font-size:10px;font-weight:800;color:{accent};background:#FFFFFF;border:1px solid #F2D8D6;border-radius:999px;padding:4px 8px;white-space:nowrap;'>{len(items)} points</div>
</div>
{items_html}
</div>""", unsafe_allow_html=True)

st.markdown('<h2 style="color:#1CC29F;margin:10px 0 6px 0;">Metrics Boundary Note</h2>', unsafe_allow_html=True)
st.markdown('<div style="color:#5F7C76;font-size:13px;margin-bottom:14px;">What this MVP is optimizing for — and what it intentionally does not do.</div>', unsafe_allow_html=True)

boundary_html = """
<div style="background:linear-gradient(135deg,#EAF9F4 0%,#F6FFFC 100%);border:1px solid #BFE8D8;border-radius:18px;padding:18px;margin-bottom:12px;box-shadow:0 2px 8px rgba(18,122,99,0.04);">
  <div style="display:flex;align-items:center;gap:8px;margin-bottom:6px;"><div style="width:24px;height:24px;border-radius:8px;background:#E8F8F2;border:1px solid #CFEADF;display:flex;align-items:center;justify-content:center;flex:0 0 auto;"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><circle cx="12" cy="12" r="8" stroke="#127A63" stroke-width="1.8"/><circle cx="12" cy="12" r="3" stroke="#1CC29F" stroke-width="1.8"/><path d="M12 2v2M22 12h-2M12 22v-2M2 12h2" stroke="#127A63" stroke-width="1.6" stroke-linecap="round"/></svg></div><div style="font-size:11px;font-weight:800;color:#127A63;text-transform:uppercase;letter-spacing:0.4px;">North-star metric</div></div>
  <div style="font-size:20px;line-height:1.45;font-weight:800;color:#127A63;">"Increase % of shared expenses fully settled within 7 days of being added."</div>
</div>

<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin:0 0 12px 0;">
  <div style="background:#FFFFFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;">
    <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;"><div style="width:28px;height:28px;border-radius:9px;background:#E8F8F2;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M4 12h4l2 7 4-14 2 7h4" stroke="#127A63" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div style="font-weight:800;color:#127A63;font-size:14px;">How Settle Smart supports the metric</div></div>
    <div style="color:#2F5E57;font-size:12.5px;line-height:1.75;">
      • Clarifies messy expense details into a structured case.<br>
      • Detects ambiguity/blockers before settlement.<br>
      • Gives user-only next steps and a 7-day checklist.<br>
      • Improves confidence with trust checks and plain-language summaries.
    </div>
  </div>
  <div style="background:#FFF8F7;border:1px solid #F2D8D6;border-radius:16px;padding:16px;">
    <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;"><div style="width:28px;height:28px;border-radius:9px;background:#FFF1EF;border:1px solid #F2D8D6;display:flex;align-items:center;justify-content:center;flex:0 0 auto;"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><circle cx="12" cy="12" r="8" stroke="#C94A4A" stroke-width="1.8"/><path d="M8 8l8 8" stroke="#C94A4A" stroke-width="1.8" stroke-linecap="round"/></svg></div><div style="font-weight:800;color:#A03A3A;font-size:14px;">What it does NOT do (hard boundary)</div></div>
    <div style="color:#7A2E2E;font-size:12.5px;line-height:1.75;">
      • Does not move money or collect/hold payment credentials.<br>
      • Does not contact anyone on the user's behalf.<br>
      • Does not send reminders/nudges to people who owe money.<br>
      • Does not change UPI/payment flows or offer monetary incentives.
    </div>
  </div>
  <div style="background:#F7FAFF;border:1px solid #D7EFE7;border-radius:16px;padding:16px;">
    <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;"><div style="width:28px;height:28px;border-radius:9px;background:#EEF6FF;border:1px solid #D7EFE7;display:flex;align-items:center;justify-content:center;flex:0 0 auto;"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 3l2.5 5 5.5.8-4 3.9.9 5.6-4.9-2.6L7.1 18.3 8 12.7 4 8.8 9.5 8 12 3Z" stroke="#127A63" stroke-width="1.7" stroke-linejoin="round"/></svg></div><div style="font-weight:800;color:#127A63;font-size:14px;">What "success" looks like</div></div>
    <div style="color:#2F5E57;font-size:12.5px;line-height:1.75;">
      • User understands what is settled vs unclear.<br>
      • User knows the next best action.<br>
      • Expense reaches a confirmed “ready to settle/settled” state within 7 days.<br>
      • Fewer stale, ambiguous, or forgotten balances.
    </div>
  </div>
</div>

<div style="background:#F7FCFA;border:1px dashed #BFE8D8;border-radius:12px;padding:12px 14px;color:#4F6F69;font-size:12px;line-height:1.7;margin-bottom:10px;">
<span style="font-weight:700;color:#127A63;">Measurement note:</span> This prototype demonstrates the workflow and decision support. Real metric impact should be validated with user testing and before/after settlement tracking.
</div>
"""
st.markdown(boundary_html, unsafe_allow_html=True)
