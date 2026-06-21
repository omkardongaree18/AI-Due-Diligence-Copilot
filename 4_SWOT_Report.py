import streamlit as st

st.title("🧠 SWOT Report")

if "docs_uploaded" not in st.session_state or not st.session_state.docs_uploaded:
    st.warning("Please upload documents first.")
else:
    if st.button("Generate SWOT Report"):
        with st.spinner("Generating SWOT analysis..."):
            report = st.session_state.rag.generate_report(
                "SWOT Analysis with Strengths, Weaknesses, Opportunities, and Threats"
            )

        st.subheader("SWOT Analysis")
        st.write(report)