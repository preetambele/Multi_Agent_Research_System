# 🔎 Multi-Agent Research System

An AI-powered **Multi-Agent Research Assistant** that automates the complete research workflow — from discovering information to generating structured reports and self-evaluating output quality.

This project combines **LLMs + LangChain + Tool Calling + Web Search + Content Extraction** into a coordinated multi-agent pipeline.

---

## 🚀 Overview

Researching a topic manually often requires:

* Searching across multiple sources
* Reading long articles
* Summarizing findings
* Organizing insights
* Reviewing quality

This project automates that process using **specialized AI agents**.

The system accepts a research topic and performs:

1. **Search Agent** → Finds relevant web information
2. **Reader Agent** → Scrapes and extracts article content
3. **Writer Agent** → Produces a structured research report
4. **Critic Agent** → Reviews and scores the generated report

---

## ✨ Features

✅ Multi-agent architecture
✅ Automated web research
✅ URL scraping with multiple extraction strategies
✅ AI-generated structured reports
✅ Self-review and scoring mechanism
✅ Streamlit user interface
✅ Download generated reports
✅ Modular and extensible pipeline

---

## 🏗️ Architecture

```text
User Input
    │
    ▼
┌─────────────────┐
│ Search Agent    │
│ (Tavily Search) │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Reader Agent    │
│ (Web Scraping)  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Writer Agent    │
│ Generate Report │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Critic Agent    │
│ Evaluate Output │
└────────┬────────┘
         │
         ▼
Final Research Report
+ Quality Feedback
```

---

## 📂 Project Structure

```bash
Multi_Agent_Research_System/
│
├── app.py                     # Streamlit UI
├── app1.py                    # Alternative Streamlit UI
├── main.py                    # CLI execution
├── requirements.txt
│
└── src/
    ├── agents/
    │   └── agents.py
    │
    ├── pipelines/
    │   └── pipeline.py
    │
    └── tools/
        └── tools.py
```

---

## ⚙️ Tech Stack

### AI / LLM

* LangChain
* Groq API
* Llama 3.1 8B Instant

### Research Layer

* Tavily Search API

### Content Extraction

* BeautifulSoup
* Trafilatura
* Readability-LXML
* Requests

### Frontend

* Streamlit

### Utilities

* Python Dotenv

---

## 🔄 Workflow

### Step 1 — Search Agent

Uses Tavily search to collect:

* Titles
* URLs
* Search snippets

Example:

```python
search_agent.invoke(
    {
        "messages":[
            ("user","Find recent information")
        ]
    }
)
```

---

### Step 2 — Reader Agent

Selects relevant resources and extracts readable content using:

1. Trafilatura
2. Readability
3. BeautifulSoup fallback

Output:

```text
Cleaned article content
```

---

### Step 3 — Writer Agent

Creates a structured report containing:

* Introduction
* Key Findings
* Conclusion
* Source References

---

### Step 4 — Critic Agent

Evaluates report quality.

Example Output:

```text
Score: 8/10

Strengths:
- Clear structure
- Relevant findings

Areas to Improve:
- Add more sources

Verdict:
Good research coverage.
```

---

## 🛠 Installation

Clone repository:

```bash
git clone https://github.com/preetambele/Multi_Agent_Research_System.git

cd Multi_Agent_Research_System
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create `.env`

```env
GROQ_API_KEY=your_groq_key
TRAVILY_API_KEY=your_tavily_key
```

---

## ▶️ Run Application

### Streamlit UI

```bash
streamlit run app.py
```

Alternative UI:

```bash
streamlit run app1.py
```

### Run Pipeline Directly

```bash
python main.py
```

---

## 🧪 Example Research Topics

```text
Artificial Intelligence Trends 2026
Future of Robotics
Quantum Computing
Generative AI in Healthcare
Climate Change
```

---

## 📤 Output

The system generates:

### Search Results

Raw discovered web information

### Scraped Content

Extracted article text

### Final Research Report

Structured research document

### Critic Feedback

Automated quality evaluation

---

## 🔮 Future Improvements

* Memory-enabled agents
* Multi-source synthesis
* PDF export
* Citation generation
* Agent observability
* Async execution
* LangGraph orchestration
* Vector database integration

---

## 🤝 Contributing

Contributions are welcome.

Steps:

```bash
Fork
Create Branch
Commit Changes
Open Pull Request
```

---

## 📜 License

MIT License

---

## 👨‍💻 Author

**Preetam Bele**

Building AI applications using:

* LLMs
* Multi-Agent Systems
* LangChain
* RAG
* Generative AI
