"""API routes for document formatting and export."""

import logging
import os
import shutil
import tempfile

import pypandoc
from fastapi import APIRouter, HTTPException, UploadFile, File
from pydantic import BaseModel

from app.services.formatter import process_document
from app.services.parser import read_docx, read_pdf

logger = logging.getLogger(__name__)

router = APIRouter()

# In-memory store for the last formatted result (simple single-user dev setup)
_last_formatted: dict = {"text": "", "mode": "general"}

UPLOADS_DIR = "uploads"
OUTPUTS_DIR = "outputs"


class TextRequest(BaseModel):
    text: str
    mode: str = "general"


@router.post("/format/text")
async def format_text(request: TextRequest) -> dict:
    """Format raw text using the LLM.

    Args:
        request: JSON body with `text` and optional `mode`.

    Returns:
        Dict with `formatted` Markdown string and `mode`.
    """
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Input text cannot be empty.")

    try:
        result = process_document(request.text, request.mode)
    except RuntimeError as e:
        raise HTTPException(status_code=503, detail=str(e))

    _last_formatted["text"] = result
    _last_formatted["mode"] = request.mode
    logger.info("Formatted text request in mode '%s'", request.mode)
    return {"formatted": result, "mode": request.mode}


@router.post("/format/file")
async def format_file(file: UploadFile = File(...), mode: str = "general") -> dict:
    """Upload a DOCX or PDF file and return formatted Markdown.

    Args:
        file: Uploaded file (DOCX or PDF).
        mode: Formatting mode.

    Returns:
        Dict with `formatted` Markdown string and `mode`.
    """
    filename = file.filename or ""
    ext = os.path.splitext(filename)[-1].lower()

    if ext not in (".docx", ".pdf"):
        raise HTTPException(status_code=400, detail="Only .docx and .pdf files are supported.")

    os.makedirs(UPLOADS_DIR, exist_ok=True)
    dest_path = os.path.join(UPLOADS_DIR, filename)

    with open(dest_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    logger.info("Received file: %s (ext: %s)", filename, ext)

    try:
        if ext == ".docx":
            text = read_docx(dest_path)
        else:
            text = read_pdf(dest_path)
    except (FileNotFoundError, ValueError) as e:
        raise HTTPException(status_code=422, detail=str(e))

    if not text.strip():
        raise HTTPException(status_code=422, detail="Could not extract any text from the file.")

    try:
        result = process_document(text, mode)
    except RuntimeError as e:
        raise HTTPException(status_code=503, detail=str(e))

    _last_formatted["text"] = result
    _last_formatted["mode"] = mode
    logger.info("Formatted file '%s' in mode '%s'", filename, mode)
    return {"formatted": result, "mode": mode}


@router.get("/export/docx")
async def export_docx() -> dict:
    """Convert the last formatted Markdown output to a DOCX file.

    Returns:
        Dict with `formatted` content and `mode`, plus saves a DOCX to /outputs.
    """
    if not _last_formatted["text"]:
        raise HTTPException(status_code=404, detail="No formatted content available. Run /format/text or /format/file first.")

    os.makedirs(OUTPUTS_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUTS_DIR, "output.docx")

    try:
        with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False, encoding="utf-8") as tmp:
            tmp.write(_last_formatted["text"])
            tmp_path = tmp.name

        pypandoc.convert_file(tmp_path, "docx", outputfile=output_path)
        os.unlink(tmp_path)
        logger.info("Exported DOCX to %s", output_path)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"DOCX export failed: {e}")

    return {"formatted": _last_formatted["text"], "mode": _last_formatted["mode"]}
