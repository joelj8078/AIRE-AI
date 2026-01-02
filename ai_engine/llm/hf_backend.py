import os
import requests

HF_MODEL_URL = "https://api-inference.huggingface.co/models/meta-llama/Meta-Llama-3-8B-Instruct"
HF_TOKEN = os.getenv("HF_TOKEN")

def query_hf(prompt: str) -> str:
    headers = {
        "Authorization": f"Bearer {HF_TOKEN}"
    }

    payload = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": 512,
            "temperature": 0.2
        }
    }

    response = requests.post(HF_MODEL_URL, headers=headers, json=payload)
    response.raise_for_status()

    result = response.json()
    return result[0]["generated_text"]
