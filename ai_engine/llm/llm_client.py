import os
from ai_engine.llm.ollama_backend import query_ollama
from ai_engine.llm.hf_backend import query_hf

BACKEND = os.getenv("LLM_BACKEND", "ollama")

def query_llama(prompt: str) -> str:
    if BACKEND == "hf":
        return query_hf(prompt)
    return query_ollama(prompt)
