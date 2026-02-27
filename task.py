from crewai import Task
from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from tools import search_tool, FinancialDocumentTool

# Initialize tool
doc_tool = FinancialDocumentTool().read_data_tool

## 1. Data Extraction and Analysis Task
analyze_financial_document = Task(
    description=(
        "Thoroughly analyze the financial document provided at {file_path}. "
        "Extract key financial metrics including Total Revenue, Net Income, EBITDA, "
        "and Operating Margins for the current and prior periods. "
        "Use this data to answer the user's specific query: {query}. "
        "Ensure all extracted data is formatted clearly for the audit team."
    ),
    expected_output=(
        "A comprehensive financial analysis report containing: "
        "- A summary of the user's query resolution. "
        "- A table of key financial metrics extracted. "
        "- Identification of significant year-over-year trends."
    ),
    agent=financial_analyst,
    tools=[doc_tool],
    async_execution=False,
)

## 2. Document Verification Task (The Audit)
verification = Task(
    description=(
        "Audit the financial analysis report produced for the document at {file_path}. "
        "Cross-reference every number, date, and metric against the source file. "
        "Verify that the analysis is factually accurate and free of hallucinations. "
        "If any discrepancies are found, correct them immediately."
    ),
    expected_output=(
        "A verified financial data sheet. Each metric must be labeled as 'Verified'. "
        "If corrections were made, provide a summary of the changes."
    ),
    agent=verifier,
    tools=[doc_tool],
    async_execution=False,
)

## 3. Risk Assessment Task
risk_assessment = Task(
    description=(
        "Evaluate the potential risks associated with the financial performance and market "
        "context provided in the document and the query: {query}. "
        "Look for liquidity issues, debt obligations, regulatory headwinds, and "
        "macroeconomic factors mentioned in the report or found via search."
    ),
    expected_output=(
        "A professional risk assessment report identifying: "
        "- Top 3 financial risks. "
        "- Macroeconomic threats to the business model. "
        "- A risk rating (Low, Medium, High) with supporting evidence."
    ),
    agent=risk_assessor,
    tools=[search_tool],
    async_execution=False,
)

## 4. Investment Strategy Task
investment_analysis = Task(
    description=(
        "Based on the verified financial data and the identified risks, provide "
        "a professional investment recommendation for the query: {query}. "
        "Consider long-term growth prospects, valuation metrics (if available), "
        "and capital allocation strategies mentioned in the report."
    ),
    expected_output=(
        "A final investment advisory note including: "
        "- Recommendation (Buy/Hold/Sell/Neutral). "
        "- Rationale backed by the verified financial metrics. "
        "- Suggested entry points or monitoring catalysts."
    ),
    agent=investment_advisor,
    async_execution=False,
)