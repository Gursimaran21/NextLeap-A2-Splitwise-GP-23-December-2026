import pandas as pd
import streamlit as st

st.title("6) MVP User Testing")
st.caption("Test with at least 3 users from the target segment on a real task.")

st.subheader("Test plan (>= 3 users from target segment)")
st.markdown("""
- **Who:** at least 3 users from your chosen segment; include both fast settlers and slow settlers where possible.
- **Task:** use Settle Clarity on a real shared expense from the last 3 months (anonymized).
- **Method:** moderated usability test (10-15 min) + short follow-up questions.
- **Success criteria:** user understands balance, trusts/flags issues, and identifies a personal next action.
- **Privacy:** no UPI IDs, bank details, payment screenshots, phone numbers, or group-member names.
""")

st.subheader("Task script")
st.markdown("""
1. "Think of a real shared expense from the last 3 months (trip/flat/office etc.)."
2. "Enter the details into Settle Clarity (use role labels like Me/Friend A)."
3. "Read the output and tell me what you think it says."
4. "What would you do next? Would this help you settle within 7 days?"
5. "What felt confusing, unhelpful, or risky?"
""")

template = pd.DataFrame([
    {"user": "User 1", "context": "trip / slow settler / 4 people", "task_success": "", "time_taken": "", "confusion_points": "", "quotes": "", "what_changed": ""},
    {"user": "User 2", "context": "flatmates / fast settler / 3 people", "task_success": "", "time_taken": "", "confusion_points": "", "quotes": "", "what_changed": ""},
    {"user": "User 3", "context": "trip / slow settler / 6 people", "task_success": "", "time_taken": "", "confusion_points": "", "quotes": "", "what_changed": ""},
])

if "testing_table" not in st.session_state:
    st.session_state["testing_table"] = template

st.subheader("Observation table")
edited = st.data_editor(st.session_state["testing_table"], num_rows="dynamic", use_container_width=True)
st.session_state["testing_table"] = edited

st.subheader("What we learned / next iteration")
learnings = st.text_area("What we learned", height=140, value=st.session_state.get("testing_notes", {}).get("learnings", ""))
next_iter = st.text_area("What we would change in next iteration", height=140, value=st.session_state.get("testing_notes", {}).get("next_iteration", ""))
if st.button("Save testing notes"):
    st.session_state["testing_notes"] = {"learnings": learnings, "next_iteration": next_iter}
    st.success("Saved.")

st.download_button("Download testing notes (CSV)", data=edited.to_csv(index=False), file_name="user_testing.csv", mime="text/csv")
