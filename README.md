# 📚 DocuMind AI – RAG Document Chatbot

**Chat with your documents using local AI. Get accurate answers with source citations.**

DocuMind AI is an AI-powered document question-answering application built using Retrieval-Augmented Generation (RAG). It allows users to upload PDF, TXT, and CSV documents and ask questions based on their content.

Unlike traditional chatbots, DocuMind AI retrieves relevant information from uploaded documents and generates answers with source references, helping users understand where the information came from.

## ✨ Features

- 📄 **Multi-format document support** – Upload PDF, TXT, and CSV files.
- 🤖 **AI-powered question answering** – Ask natural-language questions about your documents.
- 🔍 **Semantic search** – Retrieve relevant document chunks using vector embeddings.
- 📌 **Source citations** – View the source filename, page or row number, and chunk information.
- 🧠 **Local AI processing** – Uses Ollama models without requiring paid AI APIs.
- 💬 **Interactive chat interface** – Ask questions and receive document-based answers.
- 🗂️ **Document management** – Upload and view your documents through the dashboard.

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Frontend | React.js, Vite |
| Backend | Python, Flask |
| AI Framework | LangChain |
| Local LLM | Ollama – Llama 3.2 (3B) |
| Embedding Model | Ollama – nomic-embed-text |
| Vector Database | ChromaDB |
| Document Processing | PyMuPDF, Pandas |
| Styling | CSS |

## 🏗️ System Architecture

```text
                 USER
                   |
                   v
          React Frontend
                   |
                   v
           Flask REST API
                   |
          Document Upload
                   |
                   v
       PDF / TXT / CSV Loader
                   |
                   v
             Text Chunking
                   |
                   v
        Local Embedding Model
          (nomic-embed-text)
                   |
                   v
              ChromaDB
                   |
                   v
          Semantic Retrieval
                   |
                   v
          Relevant Text Chunks
                   |
                   v
          Ollama LLM
           (Llama 3.2)
                   |
                   v
         Answer + Citations
                   |
                   v
            React Frontend
```

## ⚙️ How It Works

1. **Upload:** The user uploads a PDF, TXT, or CSV document.
2. **Extraction:** The backend extracts text and relevant metadata from the document.
3. **Chunking:** The extracted text is divided into smaller chunks.
4. **Embedding:** The local embedding model converts text chunks into vector embeddings.
5. **Storage:** ChromaDB stores the embeddings and associated metadata.
6. **Retrieval:** When the user asks a question, semantic search retrieves relevant chunks.
7. **Generation:** The local LLM generates an answer using the retrieved document context.
8. **Citation:** The application displays source information to help users identify the supporting document content.

## 💻 Installation and Setup

### Prerequisites

Install the following before running the application:

- Python 3.13
- Node.js and npm
- Ollama
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/DocuMind-AI.git
cd DocuMind-AI
```

Replace `YOUR_USERNAME` with your GitHub username.

### 2. Install Ollama Models

Download and install Ollama from:

https://ollama.com/

Pull the required local models:

```bash
ollama pull llama3.2:3b
ollama pull nomic-embed-text
```

Make sure Ollama is running.

### 3. Set Up the Python Backend

Open a terminal in the project root:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install backend dependencies:

```bash
pip install -r requirements.txt
```

Start the Flask backend:

```bash
python app.py
```

Backend URL:

`http://127.0.0.1:5000`

### 4. Set Up the React Frontend

Open another terminal:

```bash
cd frontend/frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Frontend URL:

`http://localhost:5173`

## 📂 Project Structure

```text
DocuMind-AI/
│
├── backend/
│   ├── ingestion/
│   │   ├── loader.py
│   │   └── chunker.py
│   │
│   ├── rag/
│   │   ├── embeddings.py
│   │   ├── vector_store.py
│   │   ├── retriever.py
│   │   ├── generator.py
│   │   └── citations.py
│   │
│   ├── uploads/
│   ├── app.py
│   ├── config.py
│   └── requirements.txt
│
├── frontend/
│   └── frontend/
│       ├── src/
│       ├── public/
│       ├── package.json
│       └── vite.config.js
│
├── .gitignore
└── README.md
```

*The folder structure may vary slightly depending on the final implementation.*

## 📌 Example Use Case

**Upload:** A Data Structures and Algorithms PDF.

**Ask:** "Explain the analysis framework."

**Receive:** An AI-generated answer based on the uploaded document, together with source information identifying the relevant file and page or chunk.

## 🔒 Privacy and Local Processing

DocuMind AI uses locally hosted Ollama models for embeddings and answer generation. It does not require paid OpenAI API access or API keys.

Uploaded documents and the ChromaDB database are stored locally by default. Do not upload private documents, database files, or personal information to a public repository.

## 🚀 Future Improvements

- Support for additional document formats.
- Improved retrieval accuracy and relevance filtering.
- OCR support for scanned PDFs.
- Document-specific search and filtering.
- Downloadable answers and conversation history.
- Improved citation highlighting.

## 🎯 Project Objective

The objective of DocuMind AI is to make information retrieval from documents faster, easier, and more intelligent through locally running AI models and Retrieval-Augmented Generation.

## 👨‍💻 Author

**Asin Dinesh**

- GitHub: https://github.com/asindinesh

---

⭐ If you find this project interesting, consider giving the repository a star!
