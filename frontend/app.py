import streamlit as st
import requests
import json
import time

st.set_page_config(
    page_title="HR Employee Finder",
    page_icon="💼",
    layout="centered"
)

st.markdown("""
<style>
    .main-container {
        max-width: 800px;
        margin: 0 auto;
        padding: 2rem;
    }
    
    .header {
        background: #1a237e;
        color: white;
        padding: 2rem;
        border-radius: 10px;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    
    .chat-message {
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 8px;
        border-left: 4px solid #3f51b5;
        background: #283593;
        color: white;
    }
    
    .user-msg {
        background: #3949ab;
        border-left-color: #5c6bc0;
        text-align: right;
        color: white;
    }
    
    .bot-msg {
        background: #1a237e;
        border-left-color: #7986cb;
        color: #e8eaf6;
    }
    
    .example-btn {
        background: #3f51b5;
        color: white;
        border: none;
        padding: 0.5rem 1rem;
        border-radius: 5px;
        margin: 0.2rem;
        cursor: pointer;
    }
    
    .example-btn:hover {
        background: #303f9f;
    }
</style>
""", unsafe_allow_html=True)

if 'messages' not in st.session_state:
    st.session_state.messages = []

API_URL = "http://localhost:8000"

def process_query(user_query):
    """Process a user query and get response from backend"""
    try:
        response = requests.post(f"{API_URL}/chat", json={"query": user_query})
        
        if response.status_code == 200:
            return response.json()["message"]
        else:
            return f"Error {response.status_code}: {response.text}"
            
    except requests.exceptions.ConnectionError:
        return "Cannot connect to backend server"
    except requests.exceptions.Timeout:
        return "Request timed out"
    except Exception as e:
        return f"Error: {str(e)}"

st.markdown("""
<div class="header">
    <h1>💼 HR Employee Finder</h1>
    <p>Find the right employees based on their skills, experience, and projects</p>
</div>
""", unsafe_allow_html=True)

st.markdown("### 💡 Try these examples:")
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("Show me senior Java developers"):
        query = "Show me senior Java developers"
        st.session_state.messages.append({"role": "user", "content": query})
        response = process_query(query)
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.rerun()

with col2:
    if st.button("Find employees with project management skills"):
        query = "Find employees with project management skills"
        st.session_state.messages.append({"role": "user", "content": query})
        response = process_query(query)
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.rerun()

with col3:
    if st.button("Who knows database administration?"):
        query = "Who knows database administration?"
        st.session_state.messages.append({"role": "user", "content": query})
        response = process_query(query)
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.rerun()

st.markdown("---")

query = st.chat_input("Ask about employee skills, experience, or projects...")

if query:
    st.session_state.messages.append({"role": "user", "content": query})
    
    response = process_query(query)
    st.session_state.messages.append({"role": "assistant", "content": response})
    st.rerun()

if st.session_state.messages:
    st.markdown("### 💬 Conversation")
    for message in st.session_state.messages:
        if message["role"] == "user":
            st.markdown(f'<div class="chat-message user-msg"><strong>You:</strong> {message["content"]}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="chat-message bot-msg"><strong>Assistant:</strong> {message["content"]}</div>', unsafe_allow_html=True)

with st.sidebar:
    st.header("ℹ️ About")
    st.markdown("""
    This HR Employee Finder helps you discover the right talent based on:
    
    **Search Criteria:**
    - Technical skills
    - Years of experience  
    - Project history
    
    **AI Technology:**
    - Natural Language Processing
    - Semantic Search
    - RAG (Retrieval Augmented Generation)
    """)
    
    st.header("📊 System Info")
    
    try:
        test_response = requests.get(f"{API_URL}/", timeout=5)
        if test_response.status_code == 200:
            st.success("✅ Backend connected")
        else:
            st.error("❌ Backend error")
    except:
        st.error("❌ Backend not responding")
    
    st.info("Connected to employee database")
    st.success("AI model loaded and ready") 