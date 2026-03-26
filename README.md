🔄 🔥 FLOW (WITH STREAMLIT)
🧩 Step-by-step:
User uploads multiple files (Streamlit uploader)
Files saved locally
Extract text (PDF/image/text)
Chunk text
Store embeddings in ChromaDB
User enters query
Retrieve relevant chunks
Send to LLM
Show response in Streamlit chat

# 🤖 AI Learning Assistant (Multi-Modal RAG with Chat Sessions)

An intelligent AI-powered learning assistant that allows users to interact with their study materials (PDFs, text, and images) using a ChatGPT-like interface. The system uses **Retrieval-Augmented Generation (RAG)** to provide accurate, context-aware answers and supports **multi-chat sessions with persistent memory**.

---

## 🚀 Features

* 💬 **ChatGPT-like Interface**

  * Create multiple chat sessions
  * Switch between chats
  * Persistent chat history (SQLite)

* 📄 **Multi-Document Support**

  * Upload PDFs, text files, and images
  * Extract text from documents

* 🖼️ **Image OCR Support**

  * Extract text from images using Tesseract OCR

* 🧠 **RAG-based Question Answering**

  * Uses ChromaDB for vector storage
  * Retrieves relevant chunks for accurate answers

* ✨ **Hybrid AI Behavior**

  * Handles general queries (like ChatGPT)
  * Answers from uploaded documents
  * Summarizes pasted text
  * Generates study notes

* 🧪 **Extra Learning Features**

  * Notes generation
  * MCQ generation (optional)

---

## 📸 Screenshots

<p align="center">
  <img src="images/Output1.png" width="45%" />
  <img src="images/Output2.png" width="45%" />
</p>


## 🏗️ Tech Stack

* **Backend:** FastAPI
* **Frontend:** Streamlit
* **LLM:** Groq (LLaMA 3)
* **Vector DB:** ChromaDB
* **Embeddings:** Sentence Transformers
* **OCR:** Tesseract
* **Database:** SQLite

---

## 📂 Project Structure

```
project/
│
├── app/
│   ├── main.py
│   ├── routes.py
│   ├── services/
│   │   ├── embedding_service.py
│   │   ├── extraction_service.py
│   │   ├── file_service.py
│   │   ├── llm.py
│
├── data/
│   └── uploaded_files/   # (ignored in git)
│
├── chat_db.py
├── streamlit_app.py
├── requirements.txt
├── .env
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone https://github.com/diya-bosamiya3/AI-Learning-Assistant-RAG-based-Multi-Modal-Chat-System-.git
cd AI-Learning-Assistant-RAG-based-Multi-Modal-Chat-System
```

---

### 2️⃣ Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Set environment variables

Create a `.env` file:

```
GROQ_API_KEY=your_api_key_here
```

---

### 5️⃣ Install Tesseract (for OCR)

Download and install from:
https://github.com/UB-Mannheim/tesseract/wiki

Then update path in code:

```python
pytesseract.pytesseract.tesseract_cmd = r"YOUR_PATH_TO_TESSERACT.exe"
```

---

## ▶️ Running the Project

### Start FastAPI backend:

```bash
uvicorn app.main:app --reload
```

---

### Start Streamlit frontend:

```bash
streamlit run streamlit_app.py
```

---

## 🧪 How to Use

1. Upload study materials (PDF, text, images)
2. Create a new chat session
3. Ask questions or paste content
4. Get:

   * Answers from documents
   * Summaries
   * Notes
   * General AI responses

---

## 🧠 How It Works

1. Documents are uploaded and text is extracted
2. Text is split into chunks and stored in ChromaDB
3. User queries trigger retrieval of relevant chunks
4. LLM generates responses using context (RAG)
5. Chat history is stored in SQLite for persistence

---

## 🔒 GitHub Notes

The following are excluded using `.gitignore`:

* `data/uploaded_files/`
* `chat.db`
* `.env`

---

## 📌 Future Improvements

* Streaming responses (typing effect)
* Source highlighting
* Multi-user authentication
* Cloud deployment (AWS / Render)

---

## 💼 Resume Description

Built a multi-modal AI Learning Assistant using Retrieval-Augmented Generation (RAG) with FastAPI and Streamlit. Enabled querying of PDFs, text, and images (OCR) with context-aware responses. Implemented ChatGPT-like multi-session chat interface with persistent memory using SQLite.

---

## 🙌 Author

**Diya Bosamiya**
[LinkedIn](https://www.linkedin.com/in/diya-bosamiya-a9b369241)

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!
