# LLM Starter Project: Terminal Chatbot → Document Q&A → Local RAG

A 3-stage hands-on LLM project built in Python using the **Google Gemini API**, **Streamlit**, and **ChromaDB**. It demonstrates how modern AI applications evolve from a basic CLI script to a full Retrieval-Augmented Generation (RAG) system.

---

## Project Stages

| Stage | File | What It Does | Core LLM Concepts Learned |
| :--- | :--- | :--- | :--- |
| **Stage 1** | `terminal-chatbot/chatbot.py` | Command-line chatbot with multi-turn memory | API calls, conversation history, `system_instruction`, `temperature` |
| **Stage 2** | `terminal-chatbot/app.py` | Streamlit web UI for uploading a single `.txt` or `.pdf` and asking questions | Prompt grounding, PDF text extraction, Streamlit session state, context limits |
| **Stage 3** | `terminal-chatbot/rag_app.py` | Multi-document RAG web app with local vector search and source chunk viewer | Text chunking with overlap, local embeddings, vector search (ChromaDB), reducing hallucinations |

---

## Tools & Tech Stack

| Tool / Library | Purpose |
| :--- | :--- |
| **Python 3.10+** | Core programming language |
| **Google Gen AI SDK (`google-genai`)** | Connects the apps to Gemini (`gemini-3.8-flash`) |
| **Streamlit** | Builds the interactive web chat interface for Stages 2 and 3 |
| **pypdf** | Extracts text from uploaded `.pdf` files |
| **ChromaDB** | In-memory vector database with built-in local embeddings (avoids embedding API rate limits) |
| **python-dotenv** | Loads `GEMINI_API_KEY` securely from a local `.env` file |

---

## How Everything Is Connected

### Stage 1 & Stage 2 (Direct Prompting)

```text
User (Terminal or Streamlit UI)
        │
        ▼
chatbot.py / app.py  ──► pypdf extracts text (Stage 2)
        │  loads GEMINI_API_KEY from .env
        ▼
google-genai SDK (client.chats.create)
        │  sends chat history + document text in system_instruction
        ▼
Gemini API (gemini-3.8-flash)

```

### Stage 3 (RAG Pipeline)

```text
Uploaded PDFs / TXT Files
        │
        ▼
pypdf + chunk_text()  ──► splits text into 800-char overlapping chunks
        │
        ▼
ChromaDB (Local Embeddings)  ──► stores chunks & searches top 4 matches for each question
        │
        ▼
Gemini API (gemini-3.8-flash)  ──► answers using ONLY the 4 retrieved chunks

```

---

## Project Structure

```text
.
├── terminal-chatbot/
│   ├── chatbot.py      # Stage 1: Terminal chatbot
│   ├── app.py          # Stage 2: Streamlit Web UI + Single-File Q&A
│   ├── rag_app.py      # Stage 3: Multi-File RAG with ChromaDB
│   ├── .env            # Local API key (ignored by Git — you create this)
│   └── .gitignore      # Prevents .env from being uploaded
└── README.md

```

---

## How to Set Up and Run Locally

### Prerequisites

* **Python 3.10 or higher** installed
* **Git** installed
* A free **Gemini API key** from [Google AI Studio](https://aistudio.google.com/app/apikey)

### 1. Clone the Repository

```bash
git clone [https://github.com/aryan01-alt/terminal-chatbot.git](https://github.com/aryan01-alt/terminal-chatbot.git)
cd terminal-chatbot

```

### 2. Create and Activate a Virtual Environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1

```

*(If PowerShell blocks script activation, run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` once and try again, or call Python directly with `.\.venv\Scripts\python.exe`.)*

**Mac / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate

```

### 3. Install All Dependencies

```bash
pip install -U google-genai streamlit pypdf python-dotenv chromadb

```

### 4. Add Your Gemini API Key

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey) and click **Create API key**.
2. Inside the `terminal-chatbot/` folder, create a file named `.env`.
3. Paste your key in this exact format (no quotes, no spaces around `=`):

```env
GEMINI_API_KEY=your_actual_api_key_here

*(Never commit `.env` to GitHub. It is already listed in `.gitignore`.)*

---

## How to Run Each Stage

### Run Stage 1 (Terminal Chatbot)

```bash
python terminal-chatbot/chatbot.py

```

* Type any message and press **Enter**.
* Type `quit` or `exit` to stop.

### Run Stage 2 (Web UI + Single-File Q&A)

```bash
streamlit run terminal-chatbot/app.py

```

* Opens in your browser at `http://localhost:8501`.
* Upload a `.txt` or `.pdf` file in the left sidebar and ask questions about it.

### Run Stage 3 (Large / Multi-Document RAG)

```bash
streamlit run terminal-chatbot/rag_app.py

```

* Opens in your browser at `http://localhost:8501`.
* Upload one or more `.txt` or `.pdf` files in the left sidebar.
* Ask questions and click **"View retrieved chunks"** under any reply to inspect the exact passages used.
* **First-run note:** The very first time you upload a file in Stage 3, ChromaDB downloads a small (~80 MB) local embedding model once. After that, document indexing runs completely offline with no embedding API rate limits.

---

## Troubleshooting

* **Import errors in VS Code:** Make sure VS Code is using the `.venv` Python interpreter (`Ctrl + Shift + P` → **Python: Select Interpreter** → choose `.venv`).
* **API key not found:** Verify that your `.env` file is inside the `terminal-chatbot/` folder and the variable is spelled `GEMINI_API_KEY`.
* **Stopping a Streamlit app:** Press `Ctrl + C` in the terminal.
