import os
import streamlit as st
from extract import read_pdf, mask_personal, find_clauses, find_amounts
from calc import in_hand
from llm import explain

st.title("OfferLens")
st.caption("Understand your offer letter. This is not legal advice.")

key = (
    st.sidebar.text_input("Gemini API key (optional)", type="password")
    or os.getenv("GEMINI_API_KEY")
    or os.getenv("GOOGLE_API_KEY")
)
file = st.file_uploader("Upload your offer letter (PDF)", type="pdf")

if file:
    text = mask_personal(read_pdf(file))
    if not text.strip():
        st.error("No text found. This looks like a scanned PDF.")
        st.stop()

    clauses = find_clauses(text)
    st.subheader("Clauses found")
    if not clauses:
        st.info("No matching clauses found. Please read the full letter.")
    for label, sentences in clauses.items():
        with st.expander(f"{label} ({len(sentences)})"):
            for s in sentences:
                st.text(s)

    if clauses and st.button("Explain these clauses"):
        if not key:
            st.warning("Enter your Gemini API key in the sidebar.")
        else:
            try:
                for item in explain(clauses, key):
                    st.markdown(f"**{item['type']}** (risk: {item['risk']})")
                    st.text(item["quote"])
                    st.write(item["meaning"])
                    st.write("Ask HR:", item["ask_hr"])
                    st.write("Law note:", item.get("law_note", "not sure"))
                    st.caption("Source: " + item.get("source", "none"))
            except Exception as e:
                st.error(f"Could not get an explanation: {e}")

    st.subheader("Salary estimate")
    ctc0, var0 = find_amounts(text)
    ctc = st.number_input("Annual CTC (Rs)", min_value=0, value=ctc0, step=10000)
    variable = st.number_input("Variable pay per year (Rs)", min_value=0, value=var0, step=5000)
    basic_pct = st.slider("Basic salary as % of CTC", 30, 60, 40)
    pf_cap = st.checkbox("PF calculated on Rs 15,000 monthly cap", value=True)
    pt = st.number_input("Professional tax per month (Rs)", min_value=0, value=200, step=50)
    if ctc > 0:
        r = in_hand(ctc, variable, basic_pct, pf_cap, pt)
        st.metric("Estimated monthly in-hand (without variable pay)", f"Rs {r['monthly_in_hand']:,}")
        st.write(
            f"Yearly: PF Rs {r['employee_pf_year']:,}, income tax Rs {r['income_tax_year']:,}, "
            f"professional tax Rs {r['prof_tax_year']:,}. "
            f"Variable pay Rs {r['annual_variable']:,} if paid in full."
        )
        st.caption(
            "Estimate only. New tax regime, FY 2026-27. Check your basic %, "
            "PF rules and state professional tax in your offer letter."
        )

    with st.expander("Full text (email, phone, PAN, Aadhaar hidden)"):
        st.text(text)