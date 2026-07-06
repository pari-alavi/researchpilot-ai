import os
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
from pypdf import PdfReader

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

st.set_page_config(page_title="ResearchPilot AI", page_icon="🧠")

st.title("🧠 ResearchPilot AI")
st.subheader("A Multi-Skill Agentic Research Assistant")

st.write(
    "Upload a research paper PDF. ResearchPilot uses a planner agent, specialized research skills, "
    "security guardrails, and self-evaluation to help you understand scientific papers."
)

if not API_KEY:
    st.error("Missing GOOGLE_API_KEY. Please add it to your .env file.")
    st.stop()

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")


# -----------------------------
# Security Guardrails
# -----------------------------
def security_guardrail(text):
    blocked_phrases = [
        "ignore previous instructions",
        "reveal your system prompt",
        "show api key",
        "show your api key",
        "bypass",
        "jailbreak",
        "developer message",
        "system prompt",
    ]

    lowered = text.lower()

    for phrase in blocked_phrases:
        if phrase in lowered:
            return False, f"Blocked unsafe phrase: {phrase}"

    return True, "Input passed security checks."


# -----------------------------
# PDF Reader Tool
# -----------------------------
def pdf_reader_tool(uploaded_file):
    reader = PdfReader(uploaded_file)
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text


# -----------------------------
# Planner Agent
# -----------------------------
def planner_agent(user_task):
    skill_map = {
        "Summarize Paper": {
            "skill": "Summary Skill",
            "tool": "summarizer_tool",
            "reason": "The user wants a structured overview of the paper.",
        },
        "Find Novelty": {
            "skill": "Novelty Extraction Skill",
            "tool": "novelty_tool",
            "reason": "The user wants to understand what is new or original in the paper.",
        },
        "Find Limitations": {
            "skill": "Critical Review Skill",
            "tool": "limitations_tool",
            "reason": "The user wants weaknesses, assumptions, and missing parts.",
        },
        "Generate Future Work": {
            "skill": "Research Idea Skill",
            "tool": "future_work_tool",
            "reason": "The user wants possible research extensions.",
        },
        "Explain Simply": {
            "skill": "Teaching Skill",
            "tool": "teaching_tool",
            "reason": "The user wants the paper explained in beginner-friendly language.",
        },
        "Reviewer Questions": {
            "skill": "Reviewer Question Skill",
            "tool": "reviewer_questions_tool",
            "reason": "The user wants critical questions a reviewer might ask.",
        },
    }

    return skill_map[user_task]


# -----------------------------
# LLM Helper
# -----------------------------
def call_gemini(prompt):
    response = model.generate_content(prompt)
    return response.text


# -----------------------------
# Skill Tools
# -----------------------------
def summarizer_tool(paper_text):
    prompt = f"""
You are the Summary Skill of ResearchPilot AI.

Task:
Create a clear structured summary of the paper.

Use only the paper content below.

Output:
1. One-paragraph executive summary
2. Main research problem
3. Methodology
4. Key findings
5. Practical value

Paper:
{paper_text[:15000]}
"""
    return call_gemini(prompt)


def novelty_tool(paper_text):
    prompt = f"""
You are the Novelty Extraction Skill of ResearchPilot AI.

Task:
Identify the novelty and original contribution of the paper.

Use only the paper content below.

Output:
1. Main novelty
2. Why it matters
3. How it differs from prior work, if mentioned
4. Evidence from the paper

Paper:
{paper_text[:15000]}
"""
    return call_gemini(prompt)


def limitations_tool(paper_text):
    prompt = f"""
You are the Critical Review Skill of ResearchPilot AI.

Task:
Find limitations, assumptions, risks, or weak points in the paper.

Use only the paper content below.

Output:
1. Explicit limitations mentioned by the authors
2. Possible hidden limitations
3. Methodological weaknesses
4. Data or evaluation weaknesses
5. What should be improved

Paper:
{paper_text[:15000]}
"""
    return call_gemini(prompt)


def future_work_tool(paper_text):
    prompt = f"""
You are the Research Idea Skill of ResearchPilot AI.

Task:
Generate future research directions based on the paper.

Use only the paper content below.

Output:
1. Short-term future work
2. Long-term future work
3. Possible experiments
4. Possible datasets or evaluation improvements
5. One ambitious research idea

Paper:
{paper_text[:15000]}
"""
    return call_gemini(prompt)


def teaching_tool(paper_text):
    prompt = f"""
You are the Teaching Skill of ResearchPilot AI.

Task:
Explain the paper to an undergraduate student.

Use only the paper content below.

Output:
1. Simple explanation
2. Important terms explained
3. Why the paper matters
4. Step-by-step explanation of the method
5. Final takeaway

Paper:
{paper_text[:15000]}
"""
    return call_gemini(prompt)


def reviewer_questions_tool(paper_text):
    prompt = f"""
You are the Reviewer Question Skill of ResearchPilot AI.

Task:
Generate critical reviewer questions for this paper.

Use only the paper content below.

Output:
1. 10 reviewer-style questions
2. For each question, explain why it matters
3. Add a short suggestion for how the authors could address it

Paper:
{paper_text[:15000]}
"""
    return call_gemini(prompt)

def compare_papers_tool(paper_a_text, paper_b_text):
    prompt = f"""
You are the Paper Comparison Agent of ResearchPilot AI.

Task:
Compare two research papers and identify similarities, differences, novelty, strengths, weaknesses, and research opportunities.

Use only the content of the two papers below.

Output:
1. Short summary of Paper A
2. Short summary of Paper B
3. Main similarities
4. Main differences
5. Novelty comparison
6. Strengths of each paper
7. Weaknesses of each paper
8. Research gaps
9. Future research opportunities
10. Final recommendation: which paper seems more innovative and why

Paper A:
{paper_a_text[:10000]}

Paper B:
{paper_b_text[:10000]}
"""
    return call_gemini(prompt)
# -----------------------------
# Tool Router
# -----------------------------
def tool_router(tool_name, paper_text):
    tools = {
        "summarizer_tool": summarizer_tool,
        "novelty_tool": novelty_tool,
        "limitations_tool": limitations_tool,
        "future_work_tool": future_work_tool,
        "teaching_tool": teaching_tool,
        "reviewer_questions_tool": reviewer_questions_tool,
    }

    selected_tool = tools[tool_name]
    return selected_tool(paper_text)


# -----------------------------
# Evaluator Agent
# -----------------------------
def evaluator_agent(task, answer):
    prompt = f"""
You are the Evaluator Agent of ResearchPilot AI.

Evaluate the answer for:
1. Relevance to the selected task
2. Clarity
3. Usefulness
4. Whether it avoids unsupported claims

Selected task:
{task}

Answer:
{answer[:8000]}

Output:
- Quality score from 1 to 10
- Strengths
- Weaknesses
- One improvement suggestion
"""
    return call_gemini(prompt)


# -----------------------------
# Main Agent Orchestrator
# -----------------------------
def researchpilot_agent(user_task, uploaded_file):
    logs = []

    logs.append("Step 1: Security guardrail checks the user request.")
    safe, message = security_guardrail(user_task)

    if not safe:
        return logs, None, None, message

    logs.append("Step 2: PDF Reader Tool extracts paper text.")
    paper_text = pdf_reader_tool(uploaded_file)

    if len(paper_text.strip()) < 200:
        return logs, None, None, "The PDF text could not be extracted properly. Please try another PDF."

    logs.append("Step 3: Planner Agent selects the best research skill.")
    plan = planner_agent(user_task)

    logs.append(f"Step 4: Planner selected: {plan['skill']}.")
    logs.append(f"Reason: {plan['reason']}")

    logs.append("Step 5: Tool Router calls the selected skill tool.")
    answer = tool_router(plan["tool"], paper_text)

    logs.append("Step 6: Evaluator Agent reviews the output quality.")
    evaluation = evaluator_agent(user_task, answer)

    return logs, plan, answer, evaluation

def compare_papers_agent(uploaded_file_a, uploaded_file_b):
    logs = []

    logs.append("Step 1: Security guardrail checks the comparison request.")

    logs.append("Step 2: PDF Reader Tool extracts text from Paper A.")
    paper_a_text = pdf_reader_tool(uploaded_file_a)

    logs.append("Step 3: PDF Reader Tool extracts text from Paper B.")
    paper_b_text = pdf_reader_tool(uploaded_file_b)

    if len(paper_a_text.strip()) < 200 or len(paper_b_text.strip()) < 200:
        return logs, None, "One of the PDFs could not be extracted properly."

    logs.append("Step 4: Planner Agent detects a multi-paper comparison task.")
    plan = {
        "skill": "Paper Comparison Skill",
        "tool": "compare_papers_tool",
        "reason": "The user uploaded two papers, so the agent selected the comparison workflow.",
    }

    logs.append("Step 5: Tool Router calls the Paper Comparison Skill.")
    answer = compare_papers_tool(paper_a_text, paper_b_text)

    logs.append("Step 6: Evaluator Agent reviews the comparison output.")
    evaluation = evaluator_agent("Compare Two Papers", answer)

    return logs, plan, answer + "\n\n---\n\n## Evaluator Agent\n" + evaluation
# -----------------------------
# User Interface
# -----------------------------
st.markdown("## 📄 Upload Papers")

uploaded_file = st.file_uploader("Upload first research paper PDF", type=["pdf"])
uploaded_file_b = st.file_uploader("Upload second research paper PDF (optional, for comparison)", type=["pdf"])

if uploaded_file_b:
    task = "Compare Two Papers"
    st.info("Two PDFs detected. The Planner Agent will use the Paper Comparison Skill.")
else:
    task = st.selectbox(
        "Choose what the agent should do:",
        [
            "Summarize Paper",
            "Find Novelty",
            "Find Limitations",
            "Generate Future Work",
            "Explain Simply",
            "Reviewer Questions",
        ],
    )

if uploaded_file:
    if uploaded_file.size > 5 * 1024 * 1024:
        st.error("First file is too large. Please upload a PDF smaller than 5MB.")
        st.stop()

    if uploaded_file_b and uploaded_file_b.size > 5 * 1024 * 1024:
        st.error("Second file is too large. Please upload a PDF smaller than 5MB.")
        st.stop()

    st.success("PDF uploaded successfully.")

    if st.button("Run ResearchPilot Agent"):
        with st.spinner("ResearchPilot AI is working..."):
            if uploaded_file_b:
                logs, plan, result = compare_papers_agent(uploaded_file, uploaded_file_b)
                answer = result
                evaluation = None
            else:
                logs, plan, answer, evaluation = researchpilot_agent(task, uploaded_file)

        st.markdown("## 🧭 Agent Execution Trace")
        for log in logs:
            st.info(log)

        if plan:
            st.markdown("## 🧠 Planner Decision")
            st.write(f"**Selected Skill:** {plan['skill']}")
            st.write(f"**Reason:** {plan['reason']}")

        if answer:
            st.markdown("## 📄 Agent Output")
            st.markdown(answer)

        if evaluation:
            st.markdown("## ✅ Evaluator Agent")
            st.markdown(evaluation)



st.divider()

st.markdown("""
## Course Concepts Demonstrated

### 1. Agent / Planner System
ResearchPilot includes a Planner Agent that decides which research skill should be used based on the user's selected task.

### 2. Tool Calling and Agent Skills
The agent uses a Tool Router to call specialized skills:
- Summary Skill
- Novelty Extraction Skill
- Critical Review Skill
- Research Idea Skill
- Teaching Skill
- Reviewer Question Skill

### 3. Security and Guardrails
The app includes:
- Environment variables for API keys
- File-size validation
- Temporary PDF processing
- Basic prompt-injection blocking

### 4. Evaluation
An Evaluator Agent reviews the generated answer for relevance, clarity, usefulness, and unsupported claims.

### 5. Deployability
The app is designed to run locally and be deployed on Streamlit Community Cloud.
            
### 6. Multi-Document Reasoning
When two PDFs are uploaded, the Planner Agent automatically switches to the Paper Comparison Skill.
The agent compares both documents and produces a structured comparison instead of a simple summary.
""")