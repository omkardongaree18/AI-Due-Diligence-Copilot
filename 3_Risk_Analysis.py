import streamlit as st

st.title("⚠️ Risk Analysis")

if "docs_uploaded" not in st.session_state or not st.session_state.docs_uploaded:
    st.warning("Please upload documents first.")
else:
    if st.button("Generate Risk Analysis"):
        with st.spinner("Finding business, financial, and market risks..."):
            report = st.session_state.rag.generate_report(
                "Risk Analysis including financial risks, business risks, market risks, operational risks, and red flags"
            )

        st.subheader("Risk Analysis Report")
        st.write(report)