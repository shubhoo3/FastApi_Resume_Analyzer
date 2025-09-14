import os
import json
import re
from typing import Dict, Any
from dotenv import load_dotenv
import PyPDF2
from io import BytesIO
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.schema import HumanMessage, SystemMessage

load_dotenv()

def extract_text_from_pdf(pdf_bytes: bytes) -> str:
    """Extract text from PDF bytes"""
    try:
        pdf_file = BytesIO(pdf_bytes)
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        
        return text.strip()
    except Exception as e:
        raise Exception(f"Failed to extract text from PDF: {str(e)}")

def get_gemini_model():
    """Initialize and return Gemini model"""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable is not set")
    
    model_name = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
    
    llm = ChatGoogleGenerativeAI(
        model=model_name,
        google_api_key=api_key,
        temperature=0.1,
        max_tokens=4096
    )
    
    return llm

def create_analysis_prompt() -> str:
    """Create the system prompt for resume analysis"""
    return """You are an expert resume analyst and career advisor. Analyze the provided resume text and extract comprehensive information in the following JSON format.

Extract ALL possible information from the resume. Be thorough and detailed. For each section, provide as much structured data as possible.

Return ONLY valid JSON in this exact format:
{
  "personalDetails": {
    "name": "Full name if found",
    "email": "Email address if found", 
    "phone": "Phone number if found",
    "links": ["LinkedIn URL", "GitHub URL", "Portfolio URL", "Other relevant links"]
  },
  "resumeContent": {
    "summary": "Professional summary or objective if present",
    "experience": [
      {
        "company": "Company name",
        "title": "Job title/position",
        "startDate": "Start date (MM/YYYY or YYYY format)",
        "endDate": "End date or 'Present' if current",
        "description": "Detailed job description and achievements"
      }
    ],
    "education": [
      {
        "institution": "University/School name",
        "degree": "Degree type and field of study",
        "startDate": "Start date",
        "endDate": "End date or 'Present' if ongoing"
      }
    ],
    "projects": [
      {
        "name": "Project name",
        "description": "Project description and achievements",
        "tech": ["Technology 1", "Technology 2", "Technology 3"]
      }
    ],
    "certifications": [
      {
        "name": "Certification name",
        "issuer": "Issuing organization",
        "date": "Date obtained"
      }
    ]
  },
  "skills": {
    "technical": ["Programming languages", "Frameworks", "Tools", "Technologies"],
    "soft": ["Communication", "Leadership", "Teamwork", "Other soft skills"]
  },
  "feedback": {
    "rating": 8,
    "improvementAreas": "Detailed analysis of areas for improvement with specific suggestions",
    "suggestedSkills": ["Skill 1 to learn", "Skill 2 to upskill", "Skill 3 for career growth"]
  }
}

Guidelines:
1. Be extremely thorough - extract every piece of information possible
2. For experience, education, projects, and certifications, create separate entries for each item
3. Rate the resume on a scale of 1-10 based on content quality, structure, and completeness
4. Provide specific, actionable improvement suggestions
5. Suggest relevant skills based on their field and career level
6. If information is not available, use null for strings and empty arrays for lists
7. Ensure all JSON is valid and properly formatted"""

async def analyze_resume_with_gemini(pdf_bytes: bytes) -> Dict[str, Any]:
    """Analyze resume using Gemini AI"""
    try:
        # Extract text from PDF
        raw_text = extract_text_from_pdf(pdf_bytes)
        
        if not raw_text or len(raw_text.strip()) < 50:
            raise ValueError("PDF appears to be empty or contains no readable text")
        
        # Get Gemini model
        llm = get_gemini_model()
        
        # Create messages
        system_message = SystemMessage(content=create_analysis_prompt())
        human_message = HumanMessage(content=f"Please analyze this resume:\n\n{raw_text}")
        
        # Generate analysis
        messages = [system_message, human_message]
        response = await llm.agenerate([messages])
        
        # Extract and parse JSON response
        response_text = response.generations[0][0].text
        analysis_data = extract_json_from_response(response_text)
        
        # Add raw text to the result
        analysis_data["raw_text"] = raw_text
        
        return analysis_data
        
    except Exception as e:
        raise Exception(f"Failed to analyze resume: {str(e)}")

def extract_json_from_response(response_text: str) -> Dict[str, Any]:
    """Extract and parse JSON from Gemini response"""
    try:
        # Find JSON in the response
        json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
        if json_match:
            json_str = json_match.group(0)
            return json.loads(json_str)
        else:
            raise ValueError("No JSON found in response")
    except json.JSONDecodeError as e:
        # If JSON parsing fails, return a default structure
        print(f"JSON parsing failed: {e}")
        return create_default_analysis()

def create_default_analysis() -> Dict[str, Any]:
    """Create a default analysis structure if parsing fails"""
    return {
        "personalDetails": {
            "name": None,
            "email": None,
            "phone": None,
            "links": []
        },
        "resumeContent": {
            "summary": None,
            "experience": [],
            "education": [],
            "projects": [],
            "certifications": []
        },
        "skills": {
            "technical": [],
            "soft": []
        },
        "feedback": {
            "rating": 5,
            "improvementAreas": "Unable to parse resume content. Please ensure the PDF contains readable text.",
            "suggestedSkills": []
        }
    }
