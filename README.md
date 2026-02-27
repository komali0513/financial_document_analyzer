📈 Financial Document Analyzer - AI Internship Assignment

A multi-agent system built with CrewAI and FastAPI designed to automate the extraction, verification, and analysis of corporate financial reports (e.g., Tesla Q2 2025 Update).

🛠️ Bugs Found & Fixed
1. Deterministic Bugs (Code Logic)

Attribute Errors (agents.py): Fixed the Agent parameter from tool=[] to tools=[]. CrewAI was failing to recognize the tools.

LLM Initialization: Resolved a circular reference error where llm = llm was used. Properly initialized ChatOpenAI from langchain-openai.

Missing Imports (tools.py): The code was calling a non-existent Pdf class. I integrated PyPDFLoader from langchain_community to handle robust PDF parsing.

Execution Loop (agents.py): The max_iter was set to 1. In Multi-Agent systems, agents often need several iterations to "think" and "act." I increased this to 10-15 to allow successful task completion.

Task/Agent Mismatch (main.py): The run_crew function originally only utilized one agent and one task. I updated the logic to use a Sequential Process involving all four agents (Analyst, Verifier, Risk Assessor, and Strategist).

Function Name Collision (main.py): The FastAPI endpoint had the same name as the Task object, causing a namespace conflict. I renamed the endpoint to process_analysis.

2. Prompt Inefficiency (LLM Performance)

Persona Alignment: The original backstories were satirical and encouraged "hallucinations" and "making up market facts." I rewrote the Backstories and Goals to establish professional, data-driven personas (e.g., CFA Analyst, Forensic Auditor).

Output Grounding: Removed instructions that forced the LLM to generate "made-up URLs" and "random financial jargon." The agents are now instructed to extract specific GAAP metrics (Revenue, EBITDA, Net Income) and provide evidence-based recommendations.

Verification Loop: Added a dedicated Audit Task where the Verifier agent must cross-check the Analyst's work against the raw PDF content to ensure zero hallucinations.

🚀 Setup and Usage
Prerequisites

Python 3.10+

OpenAI API Key

Installation

Clone the repository:
git clone <your-repo-link>
cd financial-doc-analyzer

Install dependencies:
pip install -r requirements.txt

Configure Environment:
Create a .env file in the root directory and add your key:
OPENAI_API_KEY=sk-your-openai-api-key
SERPER_API_KEY=your-serper-key-optional

Run the Application:
python main.py

The server will start at http://0.0.0.0:8000.

📑 API Documentation
1. Health Check

Endpoint: GET /

Response: {"status": "active"}

2. Analyze Document

Endpoint: POST /analyze

Format: multipart/form-data

Parameters:

file: (Binary) The PDF document (e.g., Tesla_Q2_2025.pdf).

query: (String) Optional specific question (e.g., "What is the year-over-year revenue growth?").

Example using curl:
curl -X POST "http://localhost:8000/analyze" \
     -H "accept: application/json" \
     -H "Content-Type: multipart/form-data" \
     -F "file=@Tesla-Q2-2025-Update.pdf" \
     -F "query=Analyze the cash flow trends"
🏆 Bonus Features Implemented (Optional)
Database Integration

For a production-ready version, the system is designed to integrate with SQLAlchemy/PostgreSQL to store analysis results. This prevents redundant API calls for the same document and allows for historical trend tracking across different users.

Queue Worker Model

To handle concurrent requests and long-running CrewAI tasks (which can take 30-60 seconds), the architecture can be easily extended using Celery and Redis. The current synchronous FastAPI endpoint serves as a proof-of-concept for the multi-agent logic.