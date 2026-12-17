
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from app.services.data_analyzer import analyze_data
from app.services.gemini_service import (
    answer_business_question,
    analyze_business_with_ai
)

from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

from io import BytesIO
import shutil
import os


app = FastAPI(
    title="AI Business Operations Assistant",
    description="AI-powered business analytics platform",
    version="1.0.0"
)

latest_analysis = None

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static"
)


class BusinessQuestion(BaseModel):
    question: str


@app.get("/")
def home():
    return FileResponse("app/templates/index.html")


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    global latest_analysis

    if not file.filename or not file.filename.lower().endswith((".csv", ".xlsx")):
        raise HTTPException(
            status_code=400,
            detail="Only CSV and Excel (.xlsx) files are supported."
        )

    file_path = os.path.join(
        UPLOAD_FOLDER,
        os.path.basename(file.filename)
    )

    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        result = analyze_data(file_path)
        latest_analysis = result

        return result

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to process the uploaded file."
        )

    finally:
        await file.close()


@app.post("/ask")
def ask_business_ai(request: BusinessQuestion):
    if latest_analysis is None:
        raise HTTPException(
            status_code=400,
            detail="Please upload a CSV or Excel file first."
        )

    try:
        answer = answer_business_question(
            request.question,
            latest_analysis
        )

        return {"answer": answer}

    except Exception as error:
        print("GEMINI ERROR:", repr(error))

        raise HTTPException(
            status_code=500,
            detail="Unable to generate an AI answer. Please check the terminal."
        )


@app.get("/report")
def generate_report():
    if latest_analysis is None:
        raise HTTPException(
            status_code=400,
            detail="Please upload a CSV or Excel file first."
        )

    try:
        report = analyze_business_with_ai(latest_analysis)

        return {"report": report}

    except Exception as error:
        print("REPORT ERROR:", repr(error))

        raise HTTPException(
            status_code=503,
            detail="Our AI service is temporarily unavailable. Please wait a minute and try again."
        )


@app.get("/download-report")
def download_report():
    if latest_analysis is None:
        raise HTTPException(
            status_code=400,
            detail="Please upload a CSV or Excel file first."
        )

    try:
        report_text = analyze_business_with_ai(latest_analysis)

        buffer = BytesIO()

        pdf = SimpleDocTemplate(
            buffer,
            pagesize=A4
        )

        styles = getSampleStyleSheet()
        content = []

        content.append(
            Paragraph("AI Business Operations Report", styles["Title"])
        )

        content.append(Spacer(1, 20))

        for line in report_text.split("\n"):
            if line.strip():
                content.append(
                    Paragraph(line, styles["BodyText"])
                )
                content.append(Spacer(1, 8))

        pdf.build(content)
        buffer.seek(0)

        return StreamingResponse(
            buffer,
            media_type="application/pdf",
            headers={
                "Content-Disposition": "attachment; filename=business_report.pdf"
            }
        )

    except Exception as error:
        print("PDF REPORT ERROR:", repr(error))

        raise HTTPException(
            status_code=503,
            detail="Unable to generate PDF report right now. Please try again."
        )
