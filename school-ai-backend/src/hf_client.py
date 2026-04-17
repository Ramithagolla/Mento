"""
Simple Hugging Face Inference API client using requests.
It reads HF_API_KEY and MODEL from config.py
"""

import requests
from config import HF_API_KEY, HF_MODEL

HF_API_URL = f"https://api-inference.huggingface.co/models/{HF_MODEL}"

if not HF_API_KEY:
    raise RuntimeError("HF_API_KEY is not set. Set the HF_API_KEY environment variable.")

HEADERS = {
    "Authorization": f"Bearer {HF_API_KEY}",
    "Content-Type": "application/json"
}

def query_model(payload: dict, timeout: int = 60):
    """
    payload example for conversational/text generation:
      {"inputs": "Hello, how are you?"}
    or a dict as required by the model.
    Returns the model's JSON response or raises an exception.
    """
    resp = requests.post(HF_API_URL, headers=HEADERS, json=payload, timeout=timeout)
    resp.raise_for_status()
    return resp.json()

def chat_with_model(message: str, history: list = None):
    """
    For BlenderBot-like models, simple text input works.
    We send inputs as the message. You can extend this to use conversation
    formats or meta parameters (max_length, temperature, etc).
    """
    body = {"inputs": message}
    # Optionally add parameters e.g.
    # body["parameters"] = {"max_new_tokens": 128, "temperature": 0.7}
    out = query_model(body)
    # Different models return different shapes; for text-generation it's often a list of objects or a string.
    # We try to normalize:
    if isinstance(out, list) and len(out) > 0:
        # models often return [{'generated_text': "..."}]
        first = out[0]
        if isinstance(first, dict) and "generated_text" in first:
            return first["generated_text"]
        # some models return plain string inside list
        return str(first)
    if isinstance(out, dict) and "generated_text" in out:
        return out["generated_text"]
    return str(out)
