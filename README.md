# ✈️ AI Travel Planner using LangGraph

An intelligent **Multi-Agent AI Travel Planner** built using **LangGraph**, **FastAPI**, and **Streamlit**. The application recommends travel destinations based on user preferences, analyzes multiple travel factors in parallel, and selects the most suitable destination using an AI-powered decision agent.

---

## 🚀 Features

- 🤖 Multi-Agent workflow using LangGraph
- ⚡ Parallel agent execution
- 🧠 Shared LLM across all agents
- 🌍 Personalized destination recommendations
- 🌤 Climate analysis
- 🗺 Geographical analysis
- 🚗 Travel time estimation
- 🏨 Accommodation cost estimation
- 🍽 Food cost estimation
- ⭐ AI-based final destination recommendation
- 🌐 FastAPI backend
- 🎨 Streamlit frontend
- 📦 Modular project structure
- 🔒 Environment variable support using `.env`

---

## ⚙️ Technologies Used

- Python
- LangGraph
- LangChain
- Groq LLM
- FastAPI
- Streamlit
- Pydantic
- Python-dotenv

---

## 🔄 Workflow

### Initial Agent
- Understands user preferences.
- Recommends four travel destinations.

### Parallel Agents

The following agents execute simultaneously:

- Climate Agent
- Location Agent
- Travel Time Agent
- Accommodation & Culinary Cost Agent

### Concluder Agent

The Concluder compares all destinations using:

- User preferences
- Climate
- Geography
- Travel time
- Estimated travel cost

and recommends the most suitable destination.

---

## 📸 Sample Input

**Current Location**

```
Patna
```

**Travel Request**

```
I want a peaceful hill station for a 5-day vacation with cool weather.
```

---

## 📸 Sample Output

| Destination | Climate | Geography | Travel Time | Food Cost | Hotel Cost |
|-------------|----------|-----------|-------------|-----------|------------|
| Manali | Cool | Himalayan Valley | 1 day | 5000 | 12000 |
| Shimla | Pleasant | Mountain | 18 hours | 4500 | 11000 |
| Darjeeling | Cool | Hills | 16 hours | 4800 | 10000 |
| Munnar | Mild | Western Ghats | 2 days | 5200 | 13000 |

### ⭐ Recommended Destination

**Darjeeling**

Reason:

> Darjeeling best matches your preference for a peaceful hill station with pleasant weather while maintaining reasonable travel time and overall travel cost.

---

## 🛠 Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/AI-Travel-Planner.git

cd AI-Travel-Planner
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Create `.env`

```
GROQ_API_KEY=your_api_key
```

---

## ▶️ Run Backend

```bash
uvicorn backend:app --reload
```

---

## ▶️ Run Frontend

```bash
streamlit run frontend.py
```

---

## Future Improvements

- Conversation memory using LangGraph Persistence
- Weather API integration
- Google Maps integration
- Flight price estimation
- Hotel recommendation API
- Budget optimization
- Multi-day itinerary generation
- Travel package recommendation

---

## Author

**Ayush Kumar**

B.Tech, Computer Science & Engineering

National Institute of Technology Durgapur

GitHub: https://github.com/AyushKumar1080
