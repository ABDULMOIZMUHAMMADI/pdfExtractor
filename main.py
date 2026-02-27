from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from PyPDF2 import PdfReader

app = FastAPI()

@app.post("/upload_pdf")
async def upload_pdf(file: UploadFile = File(...)):
    
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed.")
    
    
    contents = await file.read()
    if not contents:
        return JSONResponse(status_code=400, content={"success": False, "message": "PDF file is empty."})
    
    try:
        
        reader = PdfReader(file.file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
            if len(text) >= 200:
                text = text[:200]  
                break
        
        if not text.strip():
            return JSONResponse(status_code=400, content={"success": False, "message": "PDF has no readable text."})
        
        return {"success": True, "starting_text": text}
    
    except Exception as e:
        return JSONResponse(status_code=500, content={"success": False, "message": f"Error processing PDF: {str(e)}"})