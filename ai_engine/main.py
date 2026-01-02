from ai_engine.models.method_input import MethodInput
from ai_engine.agents.function_purpose_agent import analyze_method
from ai_engine.rules.vulnerability_rules import apply_vulnerability_rules
import json

method_input = MethodInput(
    binary_type="VB.NET",
    architecture="windows_x64",
    method_name="Method_001",
    assembly=[
        "push rbp",
        "mov rbp, rsp",
        "sub rsp, 0x40",
        "call System.String::Concat",
        "call strcpy",
        "ret"
    ]
)

ai_result = analyze_method(method_input)
final_result = apply_vulnerability_rules(method_input, ai_result)

print(json.dumps(final_result, indent=2))
