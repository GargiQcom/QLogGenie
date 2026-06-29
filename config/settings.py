"""
Configuration file

Purpose
-------
This file stores all configurable values used throughout the project.
Keeping configuration in one place makes it easy to:
- Change AI models
- Modify folder locations
- Adjust LLM parameters
- Change report paths
- Update supported file types

Author: Gargi Misra
"""

from pathlib import Path

API_KEY_ENV_VAR = "QGENIE_API_KEY"

# ==========================================================
# Project Directories
# ==========================================================

# Root directory of the project
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Upload folders
UPLOAD_FOLDER = PROJECT_ROOT / "uploads"
BASELINE_FOLDER = UPLOAD_FOLDER / "baseline"
CURRENT_FOLDER = UPLOAD_FOLDER / "current"

# Generated reports
REPORT_FOLDER = PROJECT_ROOT / "reports"
MARKDOWN_REPORT_FOLDER = REPORT_FOLDER / "markdown"
JSON_REPORT_FOLDER = REPORT_FOLDER / "json"

# ==========================================================
# AI Configuration
# ==========================================================

# Default LLM
MODEL_NAME = "azure::gpt-5.4"

# Generation parameters
TEMPERATURE = 0.2
MAX_OUTPUT_TOKENS = 4096

# ==========================================================
# File Configuration
# ==========================================================

# Allowed upload extensions
ALLOWED_EXTENSIONS = {".txt",".log"}

# Maximum upload size (200 MB)
MAX_FILE_SIZE_MB = 200

# Text encoding used while reading log files
TEXT_ENCODING = "utf-8"

# ==========================================================
# Report Configuration
# ==========================================================

MARKDOWN_REPORT_NAME = "boot_report.md"
JSON_REPORT_NAME = "boot_report.json"

# ==========================================================
# Logging Configuration
# ==========================================================

LOG_LEVEL = "INFO"

# ==========================================================
# Streamlit Configuration
# ==========================================================

APP_TITLE = "QlogGenie"
APP_ICON = "🛡️"
PAGE_LAYOUT = "wide"

# ==========================================================
# Boot Analysis Defaults
# ==========================================================

DEFAULT_BOOT_STATUS = "Unknown"
DEFAULT_BOOT_TIME = None
