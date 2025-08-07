# 🛃 TariffBot: AI-Powered Tariff Management Chatbot

TariffBot is an interactive AI assistant that helps users analyze tariff impacts, infer HTS codes, optimize material compositions, simulate what-if scenarios, and get alternative sourcing suggestions — all powered by a Retrieval-Augmented Generation (RAG) system and OpenAI.

> ✅ Built using **FastAPI**, **Gradio**, **ChromaDB**, and **LangChain + OpenAI** for semantic search and structured AI responses.

---

# Features

| Feature | Description |
|--------|-------------|
| **1. Tariff Impact Calculator** | Calculates landed cost using base price, tariff %, shipping, and MPF |
| **2. HTS Code Inference** | Predicts HTS code based on product name and material composition |
| **3. Material Mix Optimization** | Suggests alternative material proportions to reduce tariffs |
| **4. What-If Scenario Simulation** | Simulates cost impact of changing sourcing country or tariff %
| **5. Sourcing Suggestions** | Recommends cheaper sourcing countries with estimated cost impacts |
| **6. Semantic Search with RAG** | Answers custom tariff questions using dataset + GPT structured prompts |

---

# Tech Stack

- **Backend:** Python, FastAPI
- **Frontend:** Gradio (custom themed)
- **Vector Store:** ChromaDB
- **Embeddings:** OpenAI (via LangChain)
- **LLM:** OpenAI GPT-3.5 (via ChatCompletion)
- **Memory:** In-memory conversation context for multi-turn queries

---

# Folder Structure

TariffBot/
├── app/
│ ├── main.py # FastAPI entry point
│ ├── config.py # Loads API keys and config
│ ├── routes/ # API routes
│ ├── services/ # Business logic for each feature
│ └── rag/
│ └── build_chroma.py # Vector DB builder for tariff dataset
├── gradio_ui.py # Gradio-based UI
├── requirements.txt
└── .env # OpenAI API key


# Setup Instructions

Ensure the following are installed:

- Python 3.10+
- pip
- Internet access (for API calls)

---
1. Clone the Repository
git clone [https://github.com/yourusername/tariffbot.git](https://github.com/renireddy77/MT-Project-Tariff-/tree/main)
cd tariffbot

2. Create & Activate Virtual Environment
venv\Scripts\activate

3. Install Required Libraries
pip install -r requirements.txt

4. Set Up API Key
Create a .env file in the root folder and add your OpenAI API key:
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

5. Build Chroma Vector Index
python -m app.rag.build_chroma
You should see:
✅ Chroma DB built successfully with tariff dataset.

6. Start the Backend API
python run.py
You should see it running at:
http://127.0.0.1:8000

7. Launch the Gradio UI
Open a second terminal (same virtual environment):
python gradio.app.py

Sample Outputs:
<img width="1876" height="1136" alt="image" src="https://github.com/user-attachments/assets/ff16741e-f4ff-4a9e-87d6-055ce9776f16" />

<img width="1684" height="603" alt="image" src="https://github.com/user-attachments/assets/c398621a-9a39-4453-b749-7cf834c37528" />

<img width="1664" height="971" alt="image" src="https://github.com/user-attachments/assets/68fd7a06-2a4a-4028-8a4d-7e11e911983c" />

<img width="1620" height="1374" alt="image" src="https://github.com/user-attachments/assets/79f1890a-b4e3-4f4b-979d-562cbec9cfa9" />

<img width="1624" height="859" alt="image" src="https://github.com/user-attachments/assets/03ccdd0a-b827-44b6-9885-742183585fce" />

<img width="1459" height="535" alt="image" src="https://github.com/user-attachments/assets/f22ced11-00ca-460e-8a3b-ad7bd920eed0" />




