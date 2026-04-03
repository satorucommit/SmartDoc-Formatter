"""Core document formatting service using the local LLM."""

import logging
import os

import yaml
from tqdm import tqdm

from app.services.llm_service import format_with_llm
from app.utils.chunker import chunk_text

logger = logging.getLogger(__name__)

RULES_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "templates", "rules.yaml")

PROMPT_TEMPLATE = """You are a strict document formatting engine.
Mode: {mode}
Rules:
- Use ## for main section headings
- Use ### for subheadings
- Use dash (-) for bullet points
- Keep sentences concise, remove redundancy
- Maintain a formal, professional tone
- Do NOT add explanation or preamble
- Return ONLY formatted Markdown content

Input:
{chunk}"""


def _load_rules() -> dict:
    """Load formatting rules from the YAML config file."""
    try:
        with open(RULES_PATH, "r", encoding="utf-8") as f:
            return yaml.safe_load(f)
    except FileNotFoundError:
        logger.warning("rules.yaml not found at %s, using defaults.", RULES_PATH)
        return {}


def process_document(text: str, mode: str = "general") -> str:
    """Format a document using the local LLM.

    Loads rules, splits the input into chunks, sends each chunk to the LLM
    with a structured prompt, and returns the joined formatted output.

    Args:
        text: Raw input text to format.
        mode: Formatting mode (e.g. general, resume, report, notes, linkedin).

    Returns:
        Formatted Markdown string.
    """
    rules = _load_rules()
    valid_modes = rules.get("modes", ["general"])

    if mode not in valid_modes:
        logger.warning("Unknown mode '%s', falling back to 'general'.", mode)
        mode = "general"

    chunks = chunk_text(text)
    logger.info("Processing %d chunk(s) in mode '%s'", len(chunks), mode)

    formatted_chunks = []
    for chunk in tqdm(chunks, desc="Formatting chunks", unit="chunk"):
        prompt = PROMPT_TEMPLATE.format(mode=mode, chunk=chunk)
        result = format_with_llm(prompt)
        formatted_chunks.append(result.strip())

    return "\n\n".join(formatted_chunks)
