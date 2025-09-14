from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
import os
from dotenv import load_dotenv
from database import init_db, get_db
from models import Analysis
from analyzer import analyze_resume_with_gemini
from schemas import AnalysisResponse, AnalysisListResponse

load_dotenv()

app = FastAPI(title="Resume Analyzer API", version="1.0.0")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_event():
    """Initialize database on startup"""
    init_db()

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {"ok": True}

@app.post("/api/analyze", response_model=AnalysisResponse)
async def analyze_resume(file: UploadFile = File(...)):
    """
    Analyze a resume PDF file and extract structured information
    """
    try:
        # Validate file type
        if file.content_type != "application/pdf":
            raise HTTPException(status_code=400, detail="Only PDF files are allowed")
        
        # Validate file size (8MB limit)
        content = await file.read()
        if len(content) > 8 * 1024 * 1024:
            raise HTTPException(status_code=400, detail="File too large (max 8MB)")
        
        # Analyze the resume
        analysis_result = await analyze_resume_with_gemini(content)
        
        # Save to database
        db = next(get_db())
        
        # Create new analysis record
        analysis = Analysis(
            name=analysis_result.get("personalDetails", {}).get("name"),
            email=analysis_result.get("personalDetails", {}).get("email"),
            phone=analysis_result.get("personalDetails", {}).get("phone"),
            links=analysis_result.get("personalDetails", {}).get("links", []),
            summary=analysis_result.get("resumeContent", {}).get("summary"),
            experience=analysis_result.get("resumeContent", {}).get("experience", []),
            education=analysis_result.get("resumeContent", {}).get("education", []),
            projects=analysis_result.get("resumeContent", {}).get("projects", []),
            certifications=analysis_result.get("resumeContent", {}).get("certifications", []),
            technical_skills=analysis_result.get("skills", {}).get("technical", []),
            soft_skills=analysis_result.get("skills", {}).get("soft", []),
            rating=analysis_result.get("feedback", {}).get("rating"),
            improvement_areas=analysis_result.get("feedback", {}).get("improvementAreas"),
            suggested_skills=analysis_result.get("feedback", {}).get("suggestedSkills", []),
            original_filename=file.filename,
            raw_text=analysis_result.get("raw_text", "")
        )
        
        db.add(analysis)
        db.commit()
        db.refresh(analysis)
        
        return {"analysis": analysis}
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to analyze resume: {str(e)}")

@app.get("/api/analyses", response_model=AnalysisListResponse)
async def get_analyses():
    """
    Get list of all analyses with basic information
    """
    try:
        db = next(get_db())
        analyses = db.query(Analysis).order_by(Analysis.created_at.desc()).all()
        
        # Return only essential fields for the list view
        items = []
        for analysis in analyses:
            items.append({
                "id": analysis.id,
                "name": analysis.name,
                "email": analysis.email,
                "original_filename": analysis.original_filename,
                "created_at": analysis.created_at
            })
        
        return {"items": items}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch analyses: {str(e)}")

@app.get("/api/analyses/{analysis_id}", response_model=AnalysisResponse)
async def get_analysis(analysis_id: int):
    """
    Get detailed analysis by ID
    """
    try:
        db = next(get_db())
        analysis = db.query(Analysis).filter(Analysis.id == analysis_id).first()
        
        if not analysis:
            raise HTTPException(status_code=404, detail="Analysis not found")
        
        return {"analysis": analysis}
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch analysis: {str(e)}")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", 4000)))
