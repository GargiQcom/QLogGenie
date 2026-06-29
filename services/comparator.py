"""
AI Regression Comparator

Responsibilities
----------------
- Compare two parsed boot log JSON objects
- Build the comparison prompt
- Send the prompt to the LLM
- Parse the AI response
- Validate the response
- Return a Python dictionary

This module does NOT:
- Read files
- Save files
- Display UI

Author: Gargi Misra
"""

import json

from prompts.comparator_prompt import COMPARATOR_PROMPT
from services.ai_service import ask_llm

def compare_boot_logs(baseline_data: dict, current_data: dict) -> dict:
    
    if not baseline_data:
        raise ValueError("Baseline data is empty.")
    if not current_data:
        raise ValueError("Current data is empty.")

    baseline_json = json.dumps(baseline_data, indent=4, ensure_ascii=False)
    current_json = json.dumps(current_data, indent=4, ensure_ascii=False)

    prompt = COMPARATOR_PROMPT.format(baseline_json=baseline_json, current_json=current_json)

    response = ask_llm(prompt)

    try:
        comparison = json.loads(response)
        required_keys = {
            "regression_detected",
            "confidence",
            "severity",
            "affected_subsystem",
            "summary",
            "new_failures",
            "resolved_failures",
            "missing_boot_markers",
            "new_boot_markers",
            "boot_time_difference_seconds",
            "recommendation",
        }
        if not required_keys.issubset(comparison.keys()):
            raise RuntimeError("Comparator response is missing required fields.")
        
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"AI returned invalid JSON.\nResponse:\n{response}") from exc
    
    return comparison
