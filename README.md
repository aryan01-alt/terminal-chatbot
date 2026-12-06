
Replace the contents of your `README.md` file with this. It is written so anyone visiting your GitHub repository can 
understand the project and run it from scratch in a few minutes.

```markdown
# Terminal Chatbot & Document Q&A (LLM Starter Project)

A hands-on LLM project built in Python using the Google Gemini API. It progresses through two stages:
1. **Stage 1 (`chatbot.py`):** A lightweight terminal-based AI chatbot with multi-turn conversation memory, system instructions, and temperature control.
2. **Stage 2 (`app.py`):** A Streamlit web application that lets you upload a `.txt` or `.pdf` document and ask questions grounded strictly in that file.

---

## Tools & Tech Stack

| Tool / Library | Purpose |
| :--- | :--- |
| **Python 3.10+** | Core programming language |
| **Google Gen AI SDK (`google-genai`)** | Connects the app to Gemini (`gemini-3.8-flash`) |
| **Streamlit** | Turns the Python script into an interactive web chat UI |
| **pypdf** | Extracts text from uploaded PDF files |
| **python-dotenv** | Loads the `GEMINI_API_KEY` securely from a local `.env` file |

---

## How It Is Connected

```text
User (Terminal or Browser UI)
        │
        ▼
chatbot.py  /  app.py (Streamlit + pypdf)
        │  loads GEMINI_API_KEY from .env
        ▼
google-genai SDK (client.chats.create)
        │  sends prompt + chat history + document text
        ▼
Gemini API (gemini-3.8-flash)

```

* **Memory:** LLMs are stateless, so `client.chats.create()` manages and resends conversation history on every turn.
* **Document Q&A (Stage 2):** `pypdf` extracts text from the uploaded file and injects it into the model's `system_instruction` so answers stay grounded in the document.
* **Security:** Your API key is stored locally in `.env` and excluded from Git via `.gitignore`.

---

## Project Structure

```text
llm/
├── terminal-chatbot/
│   ├── chatbot.py      # Stage 1: Terminal chatbot
│   ├── app.py          # Stage 2: Streamlit Web UI + Document Q&A
│   ├── .env            # Local API key (not tracked by Git)
│   └── .gitignore      # Ignores .env
└── README.md

```

---

## How to Set Up and Run Locally

### 1. Clone the Repository

```bash
git clone [https://github.com/aryan01-alt/terminal-chatbot.git](https://github.com/aryan01-alt/terminal-chatbot.git)
cd terminal-chatbot

```

### 2. Create and Activate a Virtual Environment (Recommended)

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1

```

**Mac / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate

```

### 3. Install Dependencies

```bash
pip install -U google-genai streamlit pypdf python-dotenv

```

### 4. Get and Connect Your Gemini API Key

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey) and click **Create API key**.
2. Inside the `terminal-chatbot/` folder, create a file named `.env`.
3. Add your key to `.env` (no quotes or spaces):

```env
GEMINI_API_KEY=your_actual_api_key_here

### 5. Run the Project

**Option A — Run Stage 1 (Terminal Chatbot):**

```bash
python terminal-chatbot/chatbot.py

```

Type your message and press Enter. Type `quit` or `exit` to stop.

**Option B — Run Stage 2 (Web UI + Document Q&A):**

```bash
streamlit run terminal-chatbot/app.py

```

Your browser will open at `http://localhost:8501`. Upload a `.txt` or `.pdf` file in the left sidebar and start asking questions.
