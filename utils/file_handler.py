"""
File handling utilities

Responsibilities
----------------
- Create project directories
- Save uploaded files
- Read text files
- Delete uploaded files
- Validate uploaded files

Author: Gargi Misra
"""

from pathlib import Path
import shutil

from config.settings import (
    UPLOAD_FOLDER,
    BASELINE_FOLDER,
    CURRENT_FOLDER,
    REPORT_FOLDER,
    MARKDOWN_REPORT_FOLDER,
    JSON_REPORT_FOLDER,
    ALLOWED_EXTENSIONS,
    MAX_FILE_SIZE_MB,
    TEXT_ENCODING,
)

# ==========================================================
# Directory Management
# ==========================================================

def create_project_folders():
    folders = [
        UPLOAD_FOLDER,
        BASELINE_FOLDER,
        CURRENT_FOLDER,
        REPORT_FOLDER,
        MARKDOWN_REPORT_FOLDER,
        JSON_REPORT_FOLDER,
    ]
    for folder in folders:
        folder.mkdir(parents=True, exist_ok=True)

# ==========================================================
# File Validation
# ==========================================================

def is_allowed_file(filename: str) -> bool:
    extension = Path(filename).suffix.lower()
    return extension in ALLOWED_EXTENSIONS

def is_valid_file_size(file) -> bool:
    max_size = MAX_FILE_SIZE_MB * 1024 * 1024
    return file.size <= max_size

# ==========================================================
# Save Uploaded Files
# ==========================================================

def save_uploaded_file(uploaded_file, destination_folder: Path) -> Path:
    destination_folder.mkdir(parents=True, exist_ok=True)
    file_path = destination_folder / uploaded_file.name
    with open(file_path, "wb") as file:
        file.write(uploaded_file.getbuffer())
    return file_path

# ==========================================================
# Read Files
# ==========================================================

def load_text_file(file_path: Path) -> str:
    with open(file_path, "r", encoding=TEXT_ENCODING) as file:
        return file.read()

# ==========================================================
# Delete Files
# ==========================================================

def delete_file(file_path: Path):
    if file_path.exists():
        file_path.unlink()

def clear_folder(folder: Path):
    if not folder.exists():
        return
    for item in folder.iterdir():
        if item.is_file():
            item.unlink()
        elif item.is_dir():
            shutil.rmtree(item)

def clear_uploads():
    clear_folder(BASELINE_FOLDER)
    clear_folder(CURRENT_FOLDER)

# ==========================================================
# Helper Functions
# ==========================================================

def file_exists(file_path: Path) -> bool:
    return file_path.exists()

def get_file_extension(filename: str) -> str:
    return Path(filename).suffix.lower()
