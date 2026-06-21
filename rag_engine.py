import uuid
from pypdf import PdfReader
import chromadb
from google import genai


class DueDiligenceRAG:
    def __init__(self, api_key):
        self.client = genai.Client(api_key=api_key)
        self.chroma_client = chromadb.Client()
        self.collection = self.chroma_client.get_or_create_collection(
            name="due_diligence_docs"
        )

    def extract_text_from_pdf(self, pdf_file):
        reader = PdfReader(pdf_file)
        text = ""

        for page_num, page in enumerate(reader.pages):
            page_text = page.extract_text()
            if page_text:
                text += f"\n\n--- Page {page_num + 1} ---\n"
                text += page_text

        return text

    def chunk_text(self, text, chunk_size=1200, overlap=250):
        chunks = []
        start = 0

        while start < len(text):
            end = start + chunk_size
            chunks.append(text[start:end])
            start = end - overlap

        return chunks

    def get_embedding(self, text):
        response = self.client.models.embed_content(
            model="gemini-embedding-001",
            contents=text
        )
        return response.embeddings[0].values

    def add_documents(self, text, file_name):
        chunks = self.chunk_text(text)

        for i, chunk in enumerate(chunks):
            embedding = self.get_embedding(chunk)

            self.collection.add(
                ids=[str(uuid.uuid4())],
                embeddings=[embedding],
                documents=[chunk],
                metadatas=[{
                    "file_name": file_name,
                    "chunk_number": i + 1
                }]
            )

        return len(chunks)

    def retrieve_context(self, question, top_k=5):
        question_embedding = self.get_embedding(question)

        results = self.collection.query(
            query_embeddings=[question_embedding],
            n_results=top_k
        )

        documents = results["documents"][0]
        return "\n\n".join(documents)

    def generate_answer(self, question):
        context = self.retrieve_context(question)

        prompt = f"""
You are an AI Due Diligence Analyst.

Use only the provided company document context.
Give clear, professional, source-backed analysis.
If information is missing, say it is not found in the uploaded documents.

Context:
{context}

Question:
{question}

Answer:
"""

        response = self.client.models.generate_content(
            model="gemini-1.5-flash",
            contents=prompt
        )

        return response.text

    def generate_report(self, report_type):
        context = self.retrieve_context(report_type, top_k=8)

        prompt = f"""
You are an AI Due Diligence Analyst.

Generate a detailed {report_type} based only on the uploaded company documents.

Context:
{context}

Report:
"""

        response = self.client.models.generate_content(
            model="gemini-1.5-flash",
            contents=prompt
        )

        return response.text