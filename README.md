# 📚 AI Document Assistant — Multi-Document RAG Chatbot

A fully functional AI-powered document assistant web app that lets you
upload multiple PDFs or text files and chat with them simultaneously.
Built with Streamlit, LangChain, ChromaDB, and Groq (Llama 3.1).

## 🎯 Features

| Feature | Description |
|---|---|
| 📤 Multi-document Upload | Upload multiple PDFs and text files at once |
| 📋 Auto Summarization | AI automatically summarizes each document |
| 💬 Chat Interface | Ask questions across all documents simultaneously |
| 🔍 Source Citations | Answers show which document they came from |
| 🗑️ Clear Chat | Reset conversation with one click |
| 💾 Download Chat | Export full conversation as text file |

## 🖥️ App Screenshots

### Welcome Screen
- Clean 3-step instructions for new users
- Sidebar for document uploads

### Document Processing
- Auto-generates summary for each uploaded document
- Side by side summary cards for multiple documents

### Chat Interface
- Clean chat UI with user and assistant messages
- Source citations in every answer
- Persistent chat history during session

## 🏗️ How It Works

Step 1 — Upload
User uploads PDF/TXT files → Saved temporarily → Loaded by LangChain

Step 2 — Process
Documents → Split into 500 char chunks → HuggingFace Embeddings
→ Stored in ChromaDB vector store

Step 3 — Summarize
Each document → First 3000 chars → Llama 3.1 → Auto summary displayed

Step 4 — Chat
User question → ChromaDB similarity search → Top 3 relevant chunks
→ Llama 3.1 generates answer with source citation

## 📁 Project Structure

ai-document-assistant/
├── app.py            # Main Streamlit web application
├── requirements.txt  # Python dependencies
├── .gitignore        # Excludes .env, cache, vector DB
└── README.md         # Project documentation

Note: .env file not included — add your own Groq API key
Note: chroma_db/ not included — auto-generated on first run

## 🚀 How to Run

1. Clone this repo:
   git clone https://github.com/Anubhav236/ai-document-assistant.git

2. Navigate to folder:
   cd ai-document-assistant

3. Install dependencies:
   pip install -r requirements.txt

4. Get a free Groq API key:
   https://console.groq.com

5. Create a .env file in the project folder:
   GROQ_API_KEY=your-groq-api-key-here

6. Run the app:
   streamlit run app.py

7. Open browser at:
   http://localhost:8501

## 📦 Requirements

streamlit
langchain
langchain-community
langchain-groq
langchain-core
chromadb
sentence-transformers
pypdf
python-dotenv

Install all at once:
pip install -r requirements.txt

## 📦 Tech Stack

| Tool | Purpose |
|---|---|
| Streamlit | Web app framework — no HTML/CSS needed |
| LangChain | LLM application framework |
| ChromaDB | Local vector database for embeddings |
| HuggingFace Transformers | Sentence embeddings (all-MiniLM-L6-v2) |
| Groq API | Llama 3.1 8b Instant — free and fast |
| PyPDF | PDF document loader |
| python-dotenv | Manage API keys via .env file |

## 🔑 Key Concepts Demonstrated

| Concept | Implementation |
|---|---|
| RAG Pipeline | Full retrieval + generation pipeline |
| Vector Search | ChromaDB similarity search (k=3) |
| Multi-doc Handling | Process and query multiple docs simultaneously |
| Source Tracking | Metadata tagging per document chunk |
| Auto Summarization | LLM summarizes each doc automatically |
| Session State | Streamlit session state for chat history |
| File Handling | tempfile for safe upload processing |
| Caching | @st.cache_resource for embedding model |

## 🌍 Real World Use Cases

| Industry | Use Case |
|---|---|
| Legal | Query multiple contracts simultaneously |
| Healthcare | Search across patient records and research |
| Education | Chat with multiple textbooks and notes |
| Finance | Analyze multiple financial reports |
| HR | Query company policies and handbooks |
| Research | Search across multiple research papers |

## 🧠 What I Learned
- Building multi-file upload with Streamlit
- Processing and tracking multiple documents simultaneously
- Adding metadata to document chunks for source citation
- Auto-summarizing documents with LLM
- Managing Streamlit session state for chat history
- Adding chat export functionality
- Using tempfile for safe file handling
- Caching heavy operations with @st.cache_resource
- Building production-style AI web applications

## 🗺️ Part of My AI/ML Engineer Transition Roadmap
This is Week 17 — Month 5 Capstone of my 6-month journey
from Software Developer to AI/ML Engineer.

### Complete Portfolio:
| # | Project | Skills |
|---|---|---|
| 1 | 🏠 House Price Predictor | Scikit-learn, Feature Engineering |
| 2 | 🧠 CNN Image Classifier | PyTorch, Deep Learning, 99% accuracy |
| 3 | 🤖 Transformers Intro | BERT, GPT-2, HuggingFace |
| 4 | 🎬 BERT Fine-Tuning | Fine-tuning, HuggingFace Trainer |
| 5 | 🦜 LangChain Fundamentals | LangChain, Prompt Engineering, Chatbot |
| 6 | 🔍 RAG Pipeline | RAG, ChromaDB, Vector Search, PDF Query |
| 7 | 🗄️ Vector Databases | ChromaDB, Semantic Search, Knowledge Base |
| 8 | 💬 RAG Chatbot Web App | Streamlit, Full Stack AI App |
| 9 | 📚 AI Document Assistant | Multi-doc RAG, Citations, Summarization |

## 👤 Author
Anubhav Choudhary
GitHub: https://github.com/Anubhav236
LinkedIn: https://www.linkedin.com/in/anubhav-choudhary-b10a83194/?lipi=urn%3Ali%3Apage%3Ad_flagship3_profile_view_base_contact_details%3BJagtCLOfQ0u%2F1YYNG%2FCiLA%3D%3D