# 🧠 ResearchPilot AI

### A Multi-Skill Agentic Research Assistant for Scientific Papers

ResearchPilot AI is an intelligent AI agent that helps researchers and students quickly understand scientific papers.

Instead of acting like a simple chatbot, ResearchPilot uses an **agentic workflow** with planning, specialized skills, tool routing, security guardrails, and output evaluation.

---

# 🚀 Features

📄 Upload a research paper (PDF)

🧭 Planner Agent selects the best research skill

🔧 Tool Router calls specialized skills

📝 Executive Summary

💡 Novelty Extraction

⚠️ Limitation Analysis

🚀 Future Research Ideas

🎓 Beginner-Friendly Explanation

❓ Reviewer Questions

✅ Output Quality Evaluation

🛡️ Security Guardrails

---

# 🏗️ Agent Architecture

```
                User
                  │
                  ▼
           Planner Agent
                  │
                  ▼
          Tool Router Agent
                  │
 ┌───────────────────────────────────────────────┐
 │                                               │
 ▼                                               ▼

Summary Skill                            Novelty Skill

Limitations Skill                      Future Work Skill

Teaching Skill                    Reviewer Question Skill

                  │
                  ▼
          Evaluator Agent
                  │
                  ▼
             Final Answer
```

---

# 🎯 Course Concepts Demonstrated

This project demonstrates multiple concepts from the Kaggle
**AI Agents: Intensive Vibe Coding Course**.

## ✅ Agent System

A Planner Agent decides which specialized skill should be executed.

---

## ✅ Tool Calling

The Planner routes execution to different research tools.

Skills include:

- Summary Skill
- Novelty Extraction Skill
- Critical Review Skill
- Future Work Skill
- Teaching Skill
- Reviewer Question Skill

---

## ✅ Security

ResearchPilot includes several security features:

- API keys stored in `.env`
- File size validation
- Temporary PDF processing
- Prompt injection detection

---

## ✅ Evaluation

After generating an answer, an Evaluator Agent reviews:

- relevance
- clarity
- usefulness
- unsupported claims

---

## ✅ Deployability

The application is built with Streamlit and can be deployed directly to

- Streamlit Community Cloud
- Hugging Face Spaces

---

# 🛠️ Technologies

- Python
- Streamlit
- Google Gemini API
- PyPDF
- python-dotenv

---

# 📂 Project Structure

```
researchpilot-ai/

├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── assets/
└── .venv/
```

---

# ▶️ Installation

Clone the repository.

```bash
git clone https://github.com/yourusername/researchpilot-ai.git
```

Go inside the project.

```bash
cd researchpilot-ai
```

Create a virtual environment.

```bash
python -m venv .venv
```

Activate it.

Mac/Linux

```bash
source .venv/bin/activate
```

Windows

```bash
.venv\Scripts\activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

Create a `.env` file.

```text
GOOGLE_API_KEY=YOUR_API_KEY
```

Run the application.

```bash
streamlit run app.py
```

---

# 📷 Example Workflow

1. Upload a research paper PDF.

2. Choose a task.

Examples:

- Summarize Paper
- Find Novelty
- Explain Simply
- Reviewer Questions

3. The Planner Agent chooses the correct skill.

4. The selected Tool executes.

5. The Evaluator Agent reviews the response.

---

# 💡 Future Improvements

- Multi-document support

- Long-term memory

- RAG with vector database

- Citation verification

- Multi-agent collaboration

- Google ADK integration

- MCP Server integration

---

# 📜 License

MIT License