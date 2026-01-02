import json
from ai_engine.llm.llm_client import query_llama
from ai_engine.models.method_input import MethodInput

def analyze_method(method: MethodInput) -> dict:
    assembly_text = "\n".join(method.assembly)

    prompt = f"""
You are an AI reverse engineering assistant specialized in
VB.NET / .NET CLR Windows x64 executables.

Analyze the following disassembled METHOD and return ONLY valid JSON.

Return JSON in this format:
{{
  "function_purpose": "",
  "inputs": [],
  "outputs": [],
  "memory_usage": [],
  "potential_vulnerabilities": []
}}

Rules:
- Return ONLY JSON
- Do not explain anything
- If unsure, use "unknown"
- Assume Windows x64 calling convention
- Assume VB.NET CLR compiled binary

Method name: {method.method_name}

Assembly:
{assembly_text}
"""

    response = query_llama(prompt)

    try:
        return json.loads(response)
    except json.JSONDecodeError:
        return {
            "function_purpose": "parse_error",
            "inputs": [],
            "outputs": [],
            "memory_usage": [],
            "potential_vulnerabilities": ["invalid_llm_output"]
        }
