from fastapi import FastAPI, File, UploadFile, Form, HTTPException
import os
import uuid
import uvicorn

from crewai import Crew, Process
# Importing all agents and tasks to run a complete pipeline
from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from task import analyze_financial_document, verification, risk_assessment, investment_analysis

app = FastAPI(title="Financial Document Analyzer")

def run_crew(query: str, file_path: str):
    """
    Initializes the multi-agent crew and processes the document.
    """
    # Create the Crew with a professional sequential process
    financial_crew = Crew(
        agents=[
            financial_analyst, 
            verifier, 
            risk_assessor, 
            investment_advisor
        ],
        tasks=[
            analyze_financial_document, 
            verification, 
            risk_assessment, 
            investment_analysis
        ],
        process=Process.sequential,
        verbose=True # Shows the agent "thinking" in the console
    )
    
    # Pass both query and file_path into the agents' context
    result = financial_crew.kickoff(inputs={
        'query': query, 
        'file_path': file_path
    })
    
    return result

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"status": "active", "message": "Financial Document Analyzer API is operational"}

@app.post("/analyze")
async def process_analysis(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document for investment insights")
):
    """
    Endpoint to upload a PDF and receive a multi-agent financial analysis.
    """
    # Validate file type
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")

    # Generate a unique filename to handle concurrent requests
    file_id = str(uuid.uuid4())
    os.makedirs("data", exist_ok=True)
    file_path = f"data/doc_{file_id}.pdf"
    
    try:
        # Save uploaded file to local disk
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        # Ensure query isn't empty
        clean_query = query.strip() if query and query.strip() != "" else "General financial analysis"
            
        # Execute the CrewAI workflow
        # Note: We run this in a standard way; for high-scale, 
        # consider background tasks (Celery/Redis)
        response = run_crew(query=clean_query, file_path=file_path)
        
        return {
            "status": "success",
            "file_processed": file.filename,
            "query": clean_query,
            "result": str(response)
        }
        
    except Exception as e:
        # Catch errors and return a 500 response
        raise HTTPException(status_code=500, detail=f"System Error: {str(e)}")
    
    finally:
        # Cleanup: Remove the file after processing to save space and maintain privacy
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except Exception:
                pass 

if __name__ == "__main__":
    # Use reload=True only for development
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)