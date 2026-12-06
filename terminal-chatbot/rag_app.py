import chromadb
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pypdf import PdfReader

load_dotenv()


@st.cache_resource
def get_client():
    return genai.Client()


client = get_client()

st.set_page_config(page_title="Stage 3: RAG Document Chat", page_icon="🧠")
st.title("🧠 Stage 3: Chat with Large Documents (RAG)")


def extract_text(uploaded_files) -> str:
    """Extract text from one or more uploaded .txt or .pdf files."""
    all_text = []
    for file in uploaded_files:
        if file.name.endswith(".pdf"):
            reader = PdfReader(file)
            text = "\n".join(page.extract_text() or "" for page in reader.pages)
        else:
            text = file.read().decode("utf-8")
        all_text.append(f"\n{text}")
    return "\n\n".join(all_text)


def chunk_text(text: str, chunk_size: int = 800, overlap: int = 150) -> list[str]:
    """Split long text into overlapping chunks so context isn't cut off mid-sentence."""
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        start += chunk_size - overlap
    return chunks


def build_vector_store(chunks: list[str]):
    """Store chunks in ChromaDB using its built-in local embedding model (no API rate limits)."""
    chroma_client = chromadb.Client()
    try:
        chroma_client.delete_collection("docs")
    except Exception:
        pass

    collection = chroma_client.create_collection(name="docs")
    ids = [f"chunk_{i}" for i in range(len(chunks))]

    collection.add(documents=chunks, ids=ids)
    return collection

with st.sidebar:
    st.header("Upload Documents")
    uploaded_files = st.file_uploader(
        "Choose .txt or .pdf files",
        type=["txt", "pdf"],
        accept_multiple_files=True,
    )

    if uploaded_files:
        file_names = sorted([f.name for f in uploaded_files])
        if st.session_state.get("indexed_files") != file_names:
            with st.spinner("Chunking and indexing documents locally..."):
                raw_text = extract_text(uploaded_files)
                chunks = chunk_text(raw_text)
                st.session_state.collection = build_vector_store(chunks)
                st.session_state.indexed_files = file_names
                st.session_state.messages = []
            st.success(f"Indexed {len(file_names)} file(s) into {len(chunks)} chunks!")
        else:
            st.success(f"Ready: {len(file_names)} file(s) indexed")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask a question about your documents..."):
    if "collection" not in st.session_state:
        st.warning("Please upload at least one document in the sidebar first.")
        st.stop()

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Searching documents and generating answer..."):
            results = st.session_state.collection.query(
                query_texts=[prompt],
                n_results=4,
            )
            docs = results.get("documents")
            retrieved_chunks = docs[0] if docs else []
            context = "\n\n---\n\n".join(retrieved_chunks)

            rag_prompt = (
                "Answer the user's question using ONLY the context below. "
                "If the answer is not in the context, say you don't know.\n\n"
                f"Context:\n{context}\n\n"
                f"Question: {prompt}"
            )

            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=rag_prompt,
                config=types.GenerateContentConfig(temperature=0.2),
            )
            st.markdown(response.text)

            with st.expander("View retrieved chunks"):
                for idx, chunk in enumerate(retrieved_chunks, start=1):
                    st.markdown(f"**Chunk {idx}**")
                    st.caption(chunk)

    st.session_state.messages.append({"role": "assistant", "content": response.text})