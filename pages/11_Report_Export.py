import io
import json
from datetime import datetime

import streamlit as st

st.title("11) Report Export")
st.caption("Assemble a 10-slide-ready summary. Final deck must follow NextLeap rules.")

st.markdown("""
## Deck checklist (must follow)
- 10 slides max (title slide counts).
- No fellow name anywhere.
- Slide title = key message.
- Min font size: 14pt PPT/Google Slides; 26px Figma (1920x1080); 22px Canva (1920x1080).
- Links accessible. File < 40MB. Name: `NL_Splitwise.pdf` (or chosen product).
""")

problem = st.session_state.get("problem", {})
discovery = st.session_state.get("discovery_result", {})
mvp = st.session_state.get("mvp_output", {})
focus = st.session_state.get("metric_focus", {})

slides = [
    ("Shared-expense settlement drops after add because trust/clarity breaks", "Product: Splitwise (India). Metric: % shared expenses fully settled within 7 days of being added. Constraint-safe approach (no nudges/incentives/payment changes)."),
    ("Metric decomposition shows clarity, trust, and recording are product-influenceable", f"Focus: {focus.get('step','TBD')}. Rationale: {focus.get('rationale','TBD')}"),
    ("AI discovery surfaced trust/split confusion, social awkwardness, and recording gaps", json.dumps(discovery.get('synthesis',{}).get('opportunity_areas', [])[:3], ensure_ascii=False, indent=2)[:1200]),
    ("Public-data discovery was complaint-heavy; we corrected/validated with a golden set", "See AI Evidence Log: sources, 20-item golden set, agreement, 2-3 rejected/corrected outputs, bias notes."),
    ("Primary research target segment and scenario", f"Segment: {problem.get('segment','TBD')}. Scenario: {problem.get('scenario','TBD')}"),
    ("Root cause: users delay when they doubt the amount and lack a personal next step", f"Root cause: {problem.get('root_cause','TBD')}\nWorkarounds: {problem.get('workarounds','TBD')}"),
    ("Solution: Settle Clarity — AI plan for the current user only", "Structured LLM workflow: parses messy input, flags ambiguity, gives trust checks, user-only actions, manual-copy drafts, 7-day checklist. No money move/contact/nudges."),
    ("MVP works on real anonymized expense input", f"MVP output summary: {mvp.get('plain_language_summary','Run MVP to populate')}") ,
    ("Success metrics include correctness and group-safety guardrails", "North star: 7-day full settlement. Leading: user-side action, ambiguity resolved, recording. Guardrails: dispute rate, trust score, critical AI errors."),
    ("Risks: hallucination, social friction, wrong root cause — mitigated by structure and tests", "Mitigations: schema validation, no-invent rules, manual-copy only, golden-set review, user testing with fast/slow settlers."),
]

md = [f"# NL_Splitwise — 10-slide outline\nGenerated: {datetime.now().isoformat()}\n"]
for i, (title, body) in enumerate(slides, start=1):
    md.append(f"## Slide {i}: {title}\n{body}\n")
md_text = "\n".join(md)

st.text_area("Markdown outline", md_text, height=400)
st.download_button("Download Markdown", data=md_text, file_name="NL_Splitwise_outline.md", mime="text/markdown")

# Simple PDF
def make_pdf(text: str) -> bytes:
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfgen import canvas
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=A4)
    width, height = A4
    y = height - 40
    for line in text.splitlines():
        for chunk in [line[i:i+110] for i in range(0, max(1,len(line)), 110)]:
            if y < 40:
                c.showPage(); y = height - 40
            c.setFont("Helvetica", 9)
            c.drawString(40, y, chunk)
            y -= 12
    c.save()
    return buf.getvalue()

try:
    pdf = make_pdf(md_text)
    st.download_button("Download simple PDF", data=pdf, file_name="NL_Splitwise_outline.pdf", mime="application/pdf")
except Exception as e:
    st.warning(f"PDF export unavailable: {e}")
