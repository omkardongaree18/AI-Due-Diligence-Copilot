import streamlit as st
from rag_engine import DueDiligenceRAG

st.title("📁 Upload Company Documents")

api_key = st.secrets["GEMINI_API_KEY"]

if "rag" not in st.session_state:
    st.session_state.rag = DueDiligenceRAG(api_key)

if "docs_uploaded" not in st.session_state:
    st.session_state.docs_uploaded = False

uploaded_files = st.file_uploader(
    "Upload annual reports, investor PDFs, financial statements",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:
    if st.button("Create Knowledge Base"):
        total_chunks = 0

        with st.spinner("Processing documents..."):
            for file in uploaded_files:
                text = st.session_state.rag.extract_text_from_pdf(file)
                chunks = st.session_state.rag.add_documents(text, file.name)
                total_chunks += chunks

        st.session_state.docs_uploaded = True
        st.success(f"Knowledge base created with {total_chunks} chunks.")