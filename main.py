from fastapi import FastAPI, UploadFile, File, HTTPException
import pdfplumber
import io

app = FastAPI(title="PDF text Extractor API ✍🏻✍🏻✍🏻✍️✍️😆")
 
@app.get("/")
def home():
    return {"message": "PDF API is working properly"}

@app.post("/upload")
async def upload(file: UploadFile = File(...)):

     #File attached hai
    if file is None:
        raise HTTPException(
            status_code=400,
            detail={"Success": False,
                    "message": "File not attached"}
        )


    if not file.filename.endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail={"Success": False,
                    "message": "Only PDF files are allowed"}
        )


    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail={"Success": False,
                    "message": "Only PDF files are allowed"}
        )

    file_bytes = await file.read()

    if len(file_bytes) == 0:
        raise HTTPException(
            status_code=400,
            detail={"Success": False,
                    "message": "Empty PDF uploaded"}
        )


    try:
        pdf_file = pdfplumber.open(io.BytesIO(file_bytes))
    except Exception:
        raise HTTPException(
            status_code=400,
            detail={"Success": False,
                    "message": "Invalid PDF File"}
        )


    if len(pdf_file.pages) == 0:
        return {
            "Success": True,
            "Filename": file.filename,
            "message": "PDF uploaded but contains no pages",
            "extracted_text": "",
            "character_extracted": 0
        }


    full_text = ""
    for page in pdf_file.pages:
        text = page.extract_text()
        if text:
            full_text += text

    pdf_file.close()


    if full_text.strip() == "":
        return {
            "Success": True,
            "Filename": file.filename,
            "message": "PDF uploaded but no text found",
            "extracted_text": "",
            "character_extracted": 0
        }

    extracted_text = full_text.strip()[:200]

    return {
        "Success": True,
        "filename": file.filename,
        "message": "PDF uploaded and text extracted successfully",
        "extracted_text": extracted_text,
        "character_extracted": len(extracted_text)
    }