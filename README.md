# PDF RAG Chatbot (LangChain, Gemini, Streamlit)

A production-ready Retrieval Augmented Generation (RAG) chatbot that answers questions using one or more PDF documents as knowledge sources. Built with LangChain, Google Gemini, FAISS vector database, HuggingFace embeddings, and Streamlit.

---

## 🚀 Quick Start (Already Configured & Ready!)

The project environment is configured in the project root directory (`PDF-Chatbot-RAG`).

### Option 1: 1-Click Launch (Windows)
Double-click **`run.bat`** in the project directory, or run in PowerShell:
```powershell
.\run.bat
```

### Option 2: PowerShell
```powershell
.\run.ps1
```

### Option 3: Manual Terminal Command
```powershell
cd <project-directory>
.\venv\Scripts\activate
streamlit run app.py
```

Once launched, open your browser at **`http://localhost:8501`**.

---

## 🔑 Gemini API Key Setup

You need a Google Gemini API Key to chat with the model.
1. Get a free API key at [Google AI Studio](https://aistudio.google.com/).
2. You can configure it in one of two ways:
   - **Method A (Sidebar UI):** Enter the key directly into the **Gemini API Key** field in the left sidebar of the Streamlit web app.
   - **Method B (`.env` file):** Open the `.env` file in the project folder and paste your key:
     ```env
     GEMINI_API_KEY=AIzaSy...your-actual-key...
     ```

---

## 🧪 Self-Diagnostic & Test Suite

To verify that all components (PDF parsing, embeddings, FAISS indexing, chat chain) are working without errors, run:
```powershell
.\venv\Scripts\python.exe test_pipeline.py
```

---

## ✨ Features

- **Multi-PDF Extraction:** Upload native and scanned PDFs; text and bounding boxes are extracted using PyMuPDF (fitz) and Pillow.
- **Smart Chunking:** Text is split using LangChain's `RecursiveCharacterTextSplitter` with configurable chunk size and overlap.
- **Embeddings & Vector Store:** Dense embeddings generated using Sentence Transformers (`all-MiniLM-L6-v2`) and indexed with `FAISS`.
- **Source Citation & Visual Highlights:** Retrieved answers display citations, page numbers, and bounding-box highlights on rendered PDF pages.
- **Conversational Memory:** Multi-turn conversation history is maintained via LangChain `ConversationBufferMemory`.
- **Flexible LLM Backend:** Powered by Google Gemini (`gemini-1.5-flash`, `gemini-2.0-flash`, or custom models) via `ChatGoogleGenerativeAI`.
- **Interactive Streamlit UI:** Complete with document upload, chunk memory count, chat history, conversation reset, and chunk clearing.

---

## 📁 Project Architecture

- `app.py`: Streamlit frontend, state management, and user interaction.
- `run.bat` / `run.ps1`: One-click startup scripts for Windows.
- `test_pipeline.py`: Automated diagnostic verification script.
- `.env`: Environment variables and configuration (API keys, models, chunk sizes).
- `requirements.txt`: Python package dependencies.
- `src/processor.py`: PDF extraction, bounding box computation, OCR fallback, and chunking.
- `src/embedding.py`: Vector embeddings and FAISS similarity retriever.
- `src/chat.py`: LLM interface, conversational retrieval chain, and prompt templates.
- `src/config.py`: Application configuration and environment variable loading.

---

## ⚙️ Configuration Options (`.env`)

| Variable | Default | Description |
| :--- | :--- | :--- |
| `GEMINI_API_KEY` | *(None)* | Your Google Gemini API key |
| `MODEL_NAME` | `gemini-1.5-flash` | Gemini model name (`gemini-1.5-flash`, `gemini-2.0-flash`, `gemma-3-27b-it`) |
| `EMBEDDING_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Embedding model identifier |
| `TOP_K` | `4` | Number of relevant chunks retrieved per query |
| `CHUNK_SIZE` | `1000` | Target character length per text chunk |
| `CHUNK_OVERLAP` | `200` | Overlap between adjacent chunks |
| `LLM_TEMPERATURE` | `0.7` | Sampling temperature for generation |
| `MAX_TOKENS` | `2048` | Maximum output tokens per response |
