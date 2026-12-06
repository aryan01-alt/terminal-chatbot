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

st.set_page_config(page_title="Chat with Your Document", page_icon="📄")
st.title("📄 Stage 2: Chat with Your Document")


def extract_text(uploaded_file) -> str:
    """Read text from an uploaded .txt or .pdf file."""
    if uploaded_file.name.endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    return uploaded_file.read().decode("utf-8")

with st.sidebar:
    st.header("Upload a Document")
    uploaded_file = st.file_uploader("Choose a .txt or .pdf file", type=["txt", "pdf"])
    doc_text = ""

    if uploaded_file is not None:
        doc_text = extract_text(uploaded_file)
        st.success(f"Loaded: {uploaded_file.name}")
        st.caption(f"Extracted {len(doc_text):,} characters")

current_file = uploaded_file.name if uploaded_file else None
if "last_file" not in st.session_state or st.session_state.last_file != current_file:
    st.session_state.last_file = current_file
    st.session_state.messages = []

    if doc_text:
        system_prompt = (
            "You are a helpful assistant. Answer the user's questions using ONLY "
            "the document provided below. If the answer isn't in the document, say so.\n\n"
            f"--- DOCUMENT ---\n{doc_text}"
        )
    else:
        system_prompt = "You are a concise, friendly AI assistant."

    st.session_state.chat = client.chats.create(
        model="gemini-3.8-flash",
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.3,
        ),
    )

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask a question about your document..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = st.session_state.chat.send_message(prompt)
            st.markdown(response.text)

    st.session_state.messages.append({"role": "assistant", "content": response.text})