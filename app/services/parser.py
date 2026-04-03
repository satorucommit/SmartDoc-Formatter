"""Parsers for extracting text from DOCX and PDF files."""

import logging

import pdfplumber
from docx import Document

logger = logging.getLogger(__name__)


def read_docx(filepath: str) -> str:
    """Extract all text from a DOCX file.

    Args:
        filepath: Absolute or relative path to the .docx file.

    Returns:
        All paragraph text joined by newlines.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If the file cannot be parsed as a DOCX.
    """
    try:
        doc = Document(filepath)
        text = "\n".join(p.text for p in doc.paragraphs if p.text.strip())
        logger.info("Parsed DOCX: %s (%d chars)", filepath, len(text))
        return text
    except FileNotFoundError:
        raise FileNotFoundError(f"DOCX file not found: {filepath}")
    except Exception as e:
        raise ValueError(f"Failed to parse DOCX file '{filepath}': {e}")


def read_pdf(filepath: str) -> str:
    """Extract all text from a PDF file.

    Args:
        filepath: Absolute or relative path to the .pdf file.

    Returns:
        All page text joined by newlines.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If the file cannot be parsed as a PDF.
    """
    try:
        with pdfplumber.open(filepath) as pdf:
            pages = [page.extract_text() or "" for page in pdf.pages]
        text = "\n".join(p for p in pages if p.strip())
        logger.info("Parsed PDF: %s (%d chars)", filepath, len(text))
        return text
    except FileNotFoundError:
        raise FileNotFoundError(f"PDF file not found: {filepath}")
    except Exception as e:
        raise ValueError(f"Failed to parse PDF file '{filepath}': {e}")
