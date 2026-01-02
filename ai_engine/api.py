from fastapi import FastAPI, HTTPException
from ai_engine.models.method_input import MethodInput
from ai_engine.agents.function_purpose_agent import analyze_method
from ai_engine.rules.vulnerability_rules import apply_vulnerability_rules

app = FastAPI(
    title="AIRE AI Analysis API",
    description="AI-assisted reverse engineering analysis for VB.NET x64 executables",
    version="1.0"
)

@app.post("/analyze")
def analyze(method: MethodInput):
    try:
        # Step 1: AI semantic analysis
        ai_result = analyze_method(method)

        # Step 2: Rule-based post processing
        final_result = apply_vulnerability_rules(method, ai_result)

        return {
            "method_name": method.method_name,
            "analysis": final_result
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Analysis failed: {str(e)}"
        )
