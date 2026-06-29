"""
AI Root Cause Analyzer

Responsibilities
----------------
- Build the root cause analysis prompt
- Send the prompt to the LLM
- Parse the JSON response
- Validate the response
- Return a Python dictionary

This module does NOT:
- Read files
- Save files
- Display UI

Author: Gargi Misra
"""

import json

from prompts.rootcause_prompt import ROOTCAUSE_PROMPT
from services.ai_service import ask_llm

def analyze_root_cause(baseline_data: dict, current_data: dict, regression_data: dict) -> dict:
    
    if not baseline_data:
        raise ValueError("Baseline data is empty.")
    if not current_data:
        raise ValueError("Current data is empty.")
    if not regression_data:
        raise ValueError("Regression data is empty.")

    baseline_json = json.dumps(baseline_data, indent=4, ensure_ascii=False)
    current_json = json.dumps(current_data, indent=4, ensure_ascii=False)
    regression_json = json.dumps(regression_data, indent=4, ensure_ascii=False)

    prompt = ROOTCAUSE_PROMPT.format(baseline_json=baseline_json, current_json=current_json, regression_json=regression_json)

    response = ask_llm(prompt)

    try:
        analysis = json.loads(response)
        required_keys = {
            "executive_summary",
            "probable_root_cause",
            "confidence",
            "recommended_severity",
            "affected_subsystem",
            "impact",
            "supporting_evidence",
            "investigation_steps",
        }
        if not required_keys.issubset(analysis.keys()):
            raise RuntimeError("Root cause response is missing required fields.")
        
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"AI returned invalid JSON.\nResponse:\n{response}") from exc
    return analysis
