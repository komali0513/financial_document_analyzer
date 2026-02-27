import os
import re
from dotenv import load_dotenv
from crewai_tools import tool
from crewai_tools.tools.serper_dev_tool import SerperDevTool
from langchain_community.document_loaders import PyPDFLoader

load_dotenv()

## Creating search tool
# This requires SERPER_API_KEY in your .env file
search_tool = SerperDevTool()

class FinancialDocumentTool():
    
    @tool("read_data_tool")
    def read_data_tool(path: str):
        """
        Reads and extracts all text from a PDF financial document.
        Args:
            path (str): The file path to the PDF.
        Returns:
            str: The cleaned text content of the document.
        """
        if not os.path.exists(path):
            return f"Error: File not found at {path}"
        
        try:
            # Using PyPDFLoader for robust PDF parsing
            loader = PyPDFLoader(path)
            docs = loader.load()

            full_report = ""
            for data in docs:
                content = data.page_content
                
                # Optimized cleaning: Remove multiple newlines and extra spaces
                content = re.sub(r'\n\s*\n', '\n', content)
                content = re.sub(r' +', ' ', content)
                
                full_report += content + "\n"
            
            return full_report.strip()
        except Exception as e:
            return f"Error processing PDF: {str(e)}"

class InvestmentTool:
    
    @tool("analyze_investment_tool")
    def analyze_investment_tool(financial_document_data: str):
        """
        Helper tool to structure raw financial data for investment analysis.
        """
        # Clean up double spaces efficiently
        processed_data = re.sub(r' +', ' ', financial_document_data)
        
        # In a real-world scenario, this might involve specific 
        # financial ratio calculations or formatting.
        return f"Processed data for analysis: {processed_data[:500]}..."

class RiskTool:
    
    @tool("create_risk_assessment_tool")
    def create_risk_assessment_tool(financial_document_data: str):
        """
        Helper tool to identify risk-related keywords in financial text.
        """
        risk_keywords = ['volatility', 'debt', 'loss', 'decline', 'risk', 'uncertainty', 'liability']
        found_risks = [word for word in risk_keywords if word in financial_document_data.lower()]
        
        return f"Risk indicators identified: {', '.join(found_risks) if found_risks else 'No major indicators found'}"