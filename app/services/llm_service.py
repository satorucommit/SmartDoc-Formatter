"""Service for interacting with the local Ollama LLM."""

import logging
import requests

logger = logging.getLogger(__name__)

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:3b"


def format_with_llm(prompt: str) -> str:
    """Send a prompt to the local Ollama instance and return the response.

    Args:
        prompt: The formatted prompt string to send to the model.

    Returns:
        The model's text response.

    Raises:
        RuntimeError: If the LLM request fails or the response is malformed.
    """
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=120)
        response.raise_for_status()
        return response.json()["response"]
    except requests.exceptions.ConnectionError:
        raise RuntimeError(
            f"Could not connect to Ollama at {OLLAMA_URL}. "
            "Ensure Ollama is running: `ollama serve`"
        )
    except requests.exceptions.Timeout:
        raise RuntimeError("Ollama request timed out after 120 seconds.")
    except (KeyError, ValueError) as e:
        raise RuntimeError(f"Unexpected response format from Ollama: {e}")
    except requests.exceptions.HTTPError as e:
        raise RuntimeError(f"Ollama returned an error: {e}")
