import streamlit as st
import os
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_pinecone import PineconeVectorStore
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain import hub
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains.retrieval import create_retrieval_chain

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="RAG System - Dokumentenabfrage",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
        border-left: 4px solid #1f77b4;
    }
    .user-message {
        background-color: #e3f2fd;
        border-left-color: #2196f3;
    }
    .assistant-message {
        background-color: #f3e5f5;
        border-left-color: #9c27b0;
    }
    .info-box {
        background-color: #e8f5e8;
        border: 1px solid #4caf50;
        border-radius: 0.5rem;
        padding: 1rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state for chat history
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

def initialize_rag_system():
    """Initialize the RAG system components"""
    try:
        # Check if required environment variables are set
        required_vars = ['OPENAI_API_KEY', 'PINECONE_API_KEY', 'INDEX_NAME']
        missing_vars = [var for var in required_vars if not os.getenv(var)]
        
        if missing_vars:
            st.error(f"Fehlende Umgebungsvariablen: {', '.join(missing_vars)}")
            return None
        
        # Initialize components
        embeddings = OpenAIEmbeddings()
        llm = ChatOpenAI()
        vectorstore = PineconeVectorStore(
            index_name=os.environ["INDEX_NAME"], 
            embedding=embeddings
        )
        
        # Create retrieval chain
        retrieval_qa_chat_prompt = hub.pull("langchain-ai/retrieval-qa-chat")
        combine_docs_chain = create_stuff_documents_chain(
            llm=llm, 
            prompt=retrieval_qa_chat_prompt
        )
        retrieval_chain = create_retrieval_chain(
            retriever=vectorstore.as_retriever(), 
            combine_docs_chain=combine_docs_chain
        )
        
        return retrieval_chain
        
    except Exception as e:
        st.error(f"Fehler beim Initialisieren des RAG-Systems: {str(e)}")
        return None

def process_query(query, retrieval_chain):
    """Process a query using the RAG system"""
    try:
        with st.spinner("Suche nach relevanten Informationen..."):
            result = retrieval_chain.invoke(input={"input": query})
            return result.get("answer", "Keine Antwort gefunden.")
    except Exception as e:
        return f"Fehler bei der Verarbeitung: {str(e)}"

def main():
    # Header
    st.markdown('<h1 class="main-header">🤖 RAG System - Dokumentenabfrage</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Stelle Fragen zu deinen Dokumenten und erhalte intelligente Antworten</p>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Konfiguration")
        
        # Environment variables status
        st.subheader("Umgebungsvariablen")
        openai_key = "✅ Gesetzt" if os.getenv("OPENAI_API_KEY") else "❌ Fehlt"
        pinecone_key = "✅ Gesetzt" if os.getenv("PINECONE_API_KEY") else "❌ Fehlt"
        index_name = "✅ Gesetzt" if os.getenv("INDEX_NAME") else "❌ Fehlt"
        
        st.write(f"OpenAI API Key: {openai_key}")
        st.write(f"Pinecone API Key: {pinecone_key}")
        st.write(f"Index Name: {index_name}")
        
        # System info
        st.subheader("System-Informationen")
        st.write("Dieses RAG-System verwendet:")
        st.write("• OpenAI für Embeddings und LLM")
        st.write("• Pinecone als Vector Store")
        st.write("• LangChain für die Verkettung")
        
        # Clear chat button
        if st.button("🗑️ Chat-Verlauf löschen"):
            st.session_state.chat_history = []
            st.rerun()
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("💬 Chat-Interface")
        
        # Query input
        query = st.text_input(
            "Stelle deine Frage:",
            placeholder="z.B.: Was ist Pinecone? Oder: Erkläre mir das Konzept...",
            key="query_input"
        )
        
        # Process button
        if st.button("🚀 Frage senden", type="primary", use_container_width=True):
            if query.strip():
                # Initialize RAG system
                retrieval_chain = initialize_rag_system()
                
                if retrieval_chain:
                    # Add user message to chat history
                    st.session_state.chat_history.append({
                        "role": "user",
                        "content": query
                    })
                    
                    # Process query
                    answer = process_query(query, retrieval_chain)
                    
                    # Add assistant response to chat history
                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": answer
                    })
                    
                    # Clear input
                    st.rerun()
                else:
                    st.error("RAG-System konnte nicht initialisiert werden. Überprüfe deine Umgebungsvariablen.")
            else:
                st.warning("Bitte gib eine Frage ein.")
        
        # Display chat history
        if st.session_state.chat_history:
            st.subheader("📝 Chat-Verlauf")
            
            for message in st.session_state.chat_history:
                if message["role"] == "user":
                    st.markdown(f"""
                    <div class="chat-message user-message">
                        <strong>👤 Du:</strong><br>
                        {message["content"]}
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div class="chat-message assistant-message">
                        <strong>🤖 Assistent:</strong><br>
                        {message["content"]}
                    </div>
                    """, unsafe_allow_html=True)
    
    with col2:
        st.header("ℹ️ Hilfe")
        
        st.markdown("""
        **So funktioniert's:**
        
        1. Stelle eine Frage in das Eingabefeld
        2. Klicke auf "Frage senden"
        3. Das System sucht in deinen Dokumenten
        4. Du erhältst eine intelligente Antwort
        
        **Beispiel-Fragen:**
        • Was ist Pinecone?
        • Wie funktioniert das RAG-System?
        • Erkläre mir die Grundlagen von...
        • Was sind die wichtigsten Punkte zu...
        """)
        
        # Status indicator
        st.subheader("🔍 System-Status")
        
        # Check if system can be initialized
        try:
            test_chain = initialize_rag_system()
            if test_chain:
                st.success("✅ RAG-System bereit")
            else:
                st.error("❌ RAG-System nicht verfügbar")
        except:
            st.error("❌ RAG-System nicht verfügbar")

if __name__ == "__main__":
    main()
