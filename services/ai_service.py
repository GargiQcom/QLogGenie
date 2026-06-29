"""
AI Service Layer

Responsibilities
----------------
- Initialize Qgenie client
- Send prompts to the LLM
- Return generated responses
- Handle API errors

Author: Gargi Misra
"""

import os

from qgenie import QGenieClient

from config.settings import (
    MODEL_NAME,
    TEMPERATURE,
    MAX_OUTPUT_TOKENS,
    API_KEY_ENV_VAR,
)

from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv(API_KEY_ENV_VAR)
if not API_KEY:
    raise ValueError(
        "Qgenie_API_KEY not found.\n"
        "Create a .env file and add:\n"
        "Qgenie_API_KEY=YOUR_API_KEY"
    )

# ---------------------------------------------------------
# Create GenAI Client
# ---------------------------------------------------------

client = QGenieClient(api_key=API_KEY)

# ---------------------------------------------------------
# AI Service
# ---------------------------------------------------------

def ask_llm(prompt: str) -> str:

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": prompt},
                {"role": "user", "content": prompt}
            ],
            temperature=TEMPERATURE,
            max_output_tokens=MAX_OUTPUT_TOKENS,
        )
        content = response.choices[0].message.content
        if content is None:
            raise RuntimeError("Qgenie returned an empty response.")
        return content.strip()

    except Exception as exc:
        raise RuntimeError(f"Failed to communicate with Qgenie.\nReason: {exc}") from exc
