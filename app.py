import os 
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_community.chat_message_histories import ChatMessageHistory
import tempfile

load_dotenv()
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

st.set_page_config(
    page_title="AI Document Assistant",
    page_icon="📚",
    layout="wide"
)

@st.cache_resource
def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

def process_documents(uploaded_files):
    all_chunks = []
    processed = []

    for uploaded_file in uploaded_files:
        # Save to temp file
        suffix = ".pdf" if uploaded_file.name.endswith(".pdf") else ".txt"
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp.write(uploaded_file.read())
            tmp_path = tmp.name

        # Load
        if suffix == ".pdf":
            loader = PyPDFLoader(tmp_path)
        else:
            loader = TextLoader(tmp_path)

        documents = loader.load()

        # Add source metadata
        for doc in documents:
            doc.metadata["source"] = uploaded_file.name

        # Split
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=100
        )

        chunks = splitter.split_documents(documents)
        all_chunks.extend(chunks)
        processed.append(uploaded_file.name)
        os.unlink(tmp_path)


    # Create vector store
    embeddings = get_embeddings()
    vectorstore = Chroma.from_documents(
        documents=all_chunks,
        embedding=embeddings
    )

    return vectorstore, processed

def build_rag_chain(vectorstore):
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0)

    prompt = ChatPromptTemplate.from_template("""
    You are a helpful AI assistant. Answer the question based ONLY
    on the following context. Always mention which document the
    information came from.
    If the answer is not in the context, say
    "I don't have that information in the uploaded documents."

    Context:
    {context}

    Question: {question}

    Answer (mention source document):""")

    def format_docs(docs):
        formatted = []
        for doc in docs:
            source = doc.metadata.get("source", "Unknown")
            content = doc.page_content
            formatted.append(f"[Source: {source}]\n{content}")
        return "\n\n".join(formatted)

    return(
        {"context": retriever | format_docs,
         "question": RunnablePassthrough()}
         | prompt
         | llm
         | StrOutputParser()
    )

def summarize_document(text, llm):
    prompt = f"""
    Summarize the following document in 3-4 sentences:
    
    {text[:3000]}
    
    Summary:"""

    response = llm.invoke(prompt)
    return response.content

# Header ---------------------------------------------------------

st.title("📚 AI Document Assistant")
st.markdown("Upload multiple documents and chat with them using AI!")

# Sidebar -----------------------------------------------------------

with st.sidebar:
    st.header("📁 Upload Documents")
    uploaded_files = st.file_uploader(
        "Choose files (PDF or TXT)",
        type=["pdf", "txt"],
        accept_multiple_files=True
    )

    if uploaded_files:
        st.success(f"✅ {len(uploaded_files)} file(s) uploaded")
        for f in uploaded_files:
            st.markdown(f"- 📄 {f.name}")

    st.markdown("---")

    # Clear chat button 
    if st.button("🗑️ Clear Chat History"):
        st.session_state.message = []
        st.rerun()

    st.markdown("---")

    # Download chat history
    if "messages" in st.session_state and st.session_state.messages:
        chat_text = "\n\n".join([
            f"{m['role'].upper()}: {m['content']}"
            for m in st.session_state.messages
        ])
        st.download_button(
            label="💾 Download Chat",
            data=chat_text,
            file_name="chat_history.txt",
            mime="text/plain"
        )

# Main Content
if uploaded_files:
    # Process documents
    with st.spinner("Processing documents..."):
        vectorstore, processed = process_documents(uploaded_files)
        rag_chain = build_rag_chain(vectorstore)
        llm       = ChatGroq(model="openai/gpt-oss-20b", temperature=0)

    # Show document summaries
    st.markdown("---")
    st.header("📋 Document Summaries")

    cols = st.columns(len(uploaded_files))
    for i, uploaded_file in enumerate(uploaded_files):
        with cols[i]:
            st.subheader(f"📄 {uploaded_file.name}")
            uploaded_file.seek(0)
            content = uploaded_file.read().decode("utf-8", errors="ignore")
            summary= summarize_document(content, llm)
            st.write(summary)

    # Chat Interface
    st.markdown("---")
    st.header("💬 Chat With Your Documents")

    # Initialize chat history
    if "message" not in st.session_state:
        st.session_state.messages = []

    # Display chat history
    if "messages" in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    if question := st.chat_input("Ask anything about your documents..."):
        st.session_state.messages.append(
            {"role": "user", "content":question}
        )

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                answer = rag_chain.invoke(question)
                st.markdown(answer)

        st.session_state.messages.append(
            {"role": "assistant","content" : answer}
        )

else:
    # Welcome screen
    st.markdown("---")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("📤 **Step 1**\nUpload your PDF or text documents from the sidebar")

    with col2:
        st.info("🤖 **Step 2**\nAI automatically processes and summarizes them")

    with col3:
        st.info("💬 **Step 3**\nAsk any question and get answers with source citations")