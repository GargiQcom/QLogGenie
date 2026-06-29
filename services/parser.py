"""
AI Boot Log Parser

Responsibilities
----------------
- Build the parser prompt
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

from prompts.parser_prompt import PARSER_PROMPT
from services.ai_service import ask_llm

def parse_boot_log(log_text: str) -> dict:

    if not log_text.strip():
        raise ValueError("Boot log is empty.")

    prompt = PARSER_PROMPT.format(boot_log=log_text)

    response = ask_llm(prompt)

    try:
        parsed_data = json.loads(response)
        required_keys = {
            "boot_status",
            "boot_time",
            "error_count",
            "warning_count",
            "events",
            "boot_markers",
        }
        if not required_keys.issubset(parsed_data.keys()):
            raise RuntimeError("Parser response is missing required fields.")
        
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"AI returned invalid JSON.\nResponse:\n{response}") from exc
    
    return parsed_data
