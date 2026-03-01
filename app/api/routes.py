from fastapi import APIRouter, UploadFile, File, Depends
from app.ingestion.pdf_loader import extract_text
from app.ingestion.chunking import chunk_text
from app.rag.vector_store import build_vector_store
from app.rag.rag_pipeline import retrieve_relevant_chunks
from app.finance.metric_extractor import extract_metrics
from app.finance.ratio_calculator import calculate_ratios
from app.finance.risk_detector import detect_risks
from app.finance.report_generator import generate_report

router = APIRouter()

@router.post("/analyze")
async def analyze_financial_report(
    file: UploadFile = File(...),
):
    contents = await file.read()

    text = extract_text(contents)
    chunks = chunk_text(text)
    vectorstore = build_vector_store(chunks)

    context = await retrieve_relevant_chunks(vectorstore, "financial summary")

    metrics = await extract_metrics(context)
    ratios = calculate_ratios(metrics)
    risks = detect_risks(ratios)
    report = await generate_report(metrics, ratios, risks)

    return {
        "metrics": metrics,
        "ratios": ratios,
        "risks": risks,
        "investment_report": report
    }