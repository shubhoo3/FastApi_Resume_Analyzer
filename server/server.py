#!/usr/bin/env python3
"""
Startup script for the FastAPI Resume Analyzer server
"""
import uvicorn
import os
from dotenv import load_dotenv

load_dotenv()

if __name__ == "__main__":
    port = int(os.getenv("PORT", 4000))
    host = os.getenv("HOST", "0.0.0.0")
    
    print(f"Starting Resume Analyzer API on {host}:{port}")
    print("Make sure to set your GEMINI_API_KEY in the .env file")
    
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=True,
        log_level="info"
    )
