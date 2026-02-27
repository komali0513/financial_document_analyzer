import os
from dotenv import load_dotenv
from crewai import Agent
from langchain_openai import ChatOpenAI
from tools import search_tool, FinancialDocumentTool

# Load environment variables
load_dotenv()

### Loading LLM 
# Initializing GPT-4o or GPT-3.5-Turbo for professional analysis
# Ensure OPENAI_API_KEY is set in your .env file
llm = ChatOpenAI(model="gpt-4o", temperature=0.2)

# Creating a Senior Financial Analyst agent
financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="Extract and analyze key financial metrics from documents for query: {query}",
    verbose=True,
    memory=True,
    backstory=(
        "You are a seasoned financial analyst with expertise in corporate earnings, "
        "balance sheet analysis, and market trends. You specialize in identifying "
        "key performance indicators (KPIs) such as Revenue growth, EBITDA margins, "
        "and Debt-to-Equity ratios to provide objective financial insights."
    ),
    tools=[FinancialDocumentTool.read_data_tool, search_tool],
    llm=llm,
    max_iter=15, 
    allow_delegation=True
)

# Creating a document verifier agent
verifier = Agent(
    role="Financial Data Auditor",
    goal="Verify the accuracy of extracted data against the source document to ensure zero hallucinations.",
    verbose=True,
    memory=True,
    backstory=(
        "You have a background in forensic accounting and auditing. Your primary responsibility "
        "is to ensure that every number, date, and fact provided by the analyst matches the "
        "source document exactly. You are meticulous and focus on GAAP compliance and data integrity."
    ),
    tools=[FinancialDocumentTool.read_data_tool],
    llm=llm,
    max_iter=10,
    allow_delegation=True
)

# Creating an investment advisor agent
investment_advisor = Agent(
    role="Investment Strategist",
    goal="Provide professional, data-driven investment recommendations based on verified financial analysis.",
    verbose=True,
    backstory=(
        "You are an expert strategist who translates complex financial data into actionable "
        "investment advice. You focus on risk-adjusted returns, long-term value creation, "
        "and professional portfolio management. You prioritize factual evidence over market hype."
    ),
    llm=llm,
    max_iter=10,
    allow_delegation=False
)

# Creating a risk assessor agent
risk_assessor = Agent(
    role="Risk Management Expert",
    goal="Identify and quantify financial and macroeconomic risks within the document and market context.",
    verbose=True,
    backstory=(
        "You specialize in risk modeling and stress testing. You look for liquidity risks, "
        "regulatory changes, and market headwinds that could impact financial stability. "
        "Your assessments provide a sober counter-perspective to growth-focused analysis."
    ),
    tools=[search_tool],
    llm=llm,
    max_iter=10,
    allow_delegation=False
)