import streamlit as st

st.set_page_config(
    page_title="AI Due Diligence Copilot",
    page_icon="📊",
    layout="wide"
)

st.title("📊 AI Due Diligence Copilot")

st.write("""
Upload company reports, investor presentations, financial statements,
or market research documents and ask AI to analyze them.
""")

st.markdown("""
### Features
- Upload company PDFs
- Ask questions from documents
- Generate risk analysis
- Create SWOT report
- Generate executive summary
""")

st.info("Go to the sidebar and open **Upload Documents** to start.")