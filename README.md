# 🤖 HR Employee Finder Chatbot

> **AI-powered employee finder using RAG technology**

Find the right employees through natural language queries. This chatbot uses semantic search to match your requirements with employee profiles.

---

## 🚀 Quick Start

### Good to have
- Python 3.9+

### Installation

1. **Setup Environment**
   ```bash
   cd HR-chatbot
   python -m venv venv
   source venv/bin/activate  # Mac/Linux
   # venv\Scripts\activate   # Windows
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run Application**
   ```bash
   # Terminal 1: Backend
   uvicorn app.main:app --reload
   
   # Terminal 2: Frontend  
   streamlit run frontend/app.py
   ```

4. **Access**
   - Frontend: http://localhost:8501
   - API: http://localhost:8000/docs

---

## 💡 Features

- **Natural Language Queries**: Ask in plain English
- **Semantic Search**: Find employees by meaning, not just keywords
- **Skill Matching**: Matches technical skills and experience levels
- **Real-time Results**: Fast responses with loading animations
- **Smart Filtering**: Experience years, skills, projects, location

---

## 🏗️ Architecture

```
Frontend (Streamlit) → Backend (FastAPI) → RAG System → Employee Data
```

**Components:**
- **Frontend**: Streamlit chat interface with navy blue theme
- **Backend**: FastAPI with `/chat` endpoint
- **RAG System**: Sentence transformers + cosine similarity
- **Data**: JSON employee database with 15+ profiles

---

## 🛠️ Tech Stack

- **Backend**: FastAPI
- **Frontend**: Streamlit  
- **AI**: sentence-transformers (all-MiniLM-L6-v2)
- **Search**: scikit-learn cosine similarity
- **Data**: JSON (15+ employee profiles)
- **Language**: Python 3.9+


---

## 🎬 Demo

[📹 Watch Demo](https://drive.google.com/file/d/1lfNGjo1HfPAAfWxkuRYZEOW0oOYkQmPJ/view?usp=drivesdk)

---

## 🔧 Development

- **AI Tools used**: Claude & chatGpt for FE development, readme generation (partial), and overall code refactoring .

