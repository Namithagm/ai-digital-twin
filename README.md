# 🧠 AI Digital Twin

> A context-aware, memory-driven AI assistant that thinks, remembers, and decides like you.

---

## 🚀 Tech Stack

| Layer | Tech |
|-------|------|
| Backend | Python + FastAPI |
| Frontend | Streamlit |
| AI | Groq API (LLaMA 3 70B) |
| Memory | JSON file-based |
| Context | Custom aggregator |

---

## 📁 Folder Structure

```
ai-digital-twin/
│
├── backend/
│   ├── main.py            ← FastAPI routes
│   ├── context.py         ← Context aggregator
│   ├── decision_engine.py ← AI reasoning core (Groq)
│   ├── memory.py          ← Memory load/save/update
│
├── frontend/
│   └── app.py             ← Streamlit dashboard
│
├── models/
│   └── prompts.py         ← All AI prompt templates
│
├── data/
│   └── memory.json        ← Persistent memory store
│
├── .env                   ← Your API keys (create this)
├── .env.example           ← Template
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup

### 1. Clone / Download the project

```bash
cd ai-digital-twin
```

### 2. Create a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create your `.env` file

```bash
cp .env.example .env
```

Edit `.env`:
```
GROQ_API_KEY=your_groq_api_key_here
```

👉 Get your free API key at: https://console.groq.com

---

## ▶️ Run

### Terminal 1 — Start FastAPI backend

```bash
uvicorn backend.main:app --reload
```

API will run at: http://localhost:8000  
Docs at: http://localhost:8000/docs

### Terminal 2 — Start Streamlit frontend

```bash
streamlit run frontend/app.py
```

Dashboard will open at: http://localhost:8501

---

## 🧠 How It Works

```
User Input (Email / Notes / Tasks)
         ↓
Context Aggregator (combine + analyze with Groq)
         ↓
Memory Enrichment (load profile, history, patterns)
         ↓
Decision Engine (AI reasoning → action plan)
         ↓
Memory Update (save patterns, preferences, history)
         ↓
Streamlit Dashboard (display decision, insights, risks)
```

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Service info |
| GET | `/health` | Health check |
| POST | `/analyze` | Main: get AI decision |
| GET | `/memory` | View full memory |
| POST | `/memory/update-profile` | Update user profile |
| DELETE | `/memory/clear` | Reset all memory |
| GET | `/memory/history` | View session history |

---

## 🔥 Future Upgrades

- [ ] Vector DB memory (ChromaDB / Pinecone)
- [ ] Multi-agent architecture
- [ ] Voice input
- [ ] Calendar integration
- [ ] Email automation
- [ ] Learning recommendations
