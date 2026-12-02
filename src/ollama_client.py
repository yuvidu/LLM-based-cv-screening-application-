
import os
import time
import requests

from dotenv import load_dotenv

# Load configuration from the .env file
load_dotenv()

BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
)

MODEL_NAME = os.getenv(
    "OLLAMA_MODEL",
    "llama3.2:3b"
)

TIMEOUT = int(os.getenv("OLLAMA_TIMEOUT", "180"))
NUM_CTX = int(os.getenv("NUM_CTX", "8192"))


def check_connection():
    """
    Check whether Ollama is running
    and whether our selected model is installed.
    """

    try:
        response = requests.get(
            f"{BASE_URL}/api/tags",
            timeout=10
        )

        response.raise_for_status()

        models = response.json().get("models", [])

        installed_models = [
            model["name"] for model in models
        ]

        if MODEL_NAME not in installed_models:
            return False, (
                f"Model '{MODEL_NAME}' not found. "
                f"Installed models: {installed_models}"
            )

        return True, "Ollama connection successful!"

    except requests.RequestException as error:
        return False, f"Could not connect to Ollama: {error}"


def generate_response(prompt):
    """
    Send a prompt to the local LLM
    and return its response and performance information.
    """

    url = f"{BASE_URL}/api/chat"

    payload = {
        "model": MODEL_NAME,

        "messages": [
            {
                "role": "system",
                "content": (
                    "You are an HR resume information extraction "
                    "assistant. Only use information provided in "
                    "the resume. Never invent candidate information."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],

        "format": "json",
        "stream": False,

        "options": {
            "temperature": 0,
            "seed": 42,
            "num_ctx": NUM_CTX
        }
    }

    start_time = time.perf_counter()

    try:
        response = requests.post(
            url,
            json=payload,
            timeout=TIMEOUT
        )

        response.raise_for_status()

        result = response.json()

    except requests.RequestException as error:
        raise RuntimeError(
            f"Ollama request failed: {error}"
        ) from error

    elapsed_time = time.perf_counter() - start_time

    return {
        "content": result["message"]["content"],
        "latency_seconds": round(elapsed_time, 3),
        "prompt_tokens": result.get("prompt_eval_count", 0),
        "generated_tokens": result.get("eval_count", 0),
        "model": result.get("model", MODEL_NAME)
    }
