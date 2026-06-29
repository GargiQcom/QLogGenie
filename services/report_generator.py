"""
Report Generator

Responsibilities
----------------
- Generate Markdown report
- Generate JSON report
- Save reports to disk
- Return report paths

This module does NOT:
- Call AI
- Read uploaded files
- Display UI

Author: Gargi Misra
"""

import json
from pathlib import Path
from datetime import datetime
from config.settings import (
    MARKDOWN_REPORT_FOLDER,
    JSON_REPORT_FOLDER,
    MARKDOWN_REPORT_NAME,
    JSON_REPORT_NAME,
)

def generate_reports(parsed_data: dict, regression_data: dict, rootcause_data: dict, metadata: dict,) -> tuple[Path, Path]:
    
    MARKDOWN_REPORT_FOLDER.mkdir(parents=True,exist_ok=True)
    markdown_path = MARKDOWN_REPORT_FOLDER / MARKDOWN_REPORT_NAME
    markdown_content = build_markdown_report(parsed_data, regression_data, rootcause_data, metadata)
    save_markdown(markdown_content, markdown_path)

    JSON_REPORT_FOLDER.mkdir(parents=True,exist_ok=True)
    json_path = JSON_REPORT_FOLDER / JSON_REPORT_NAME
    timestamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    save_json(
        {
            "generated_on": timestamp,
            "build_information": metadata,
            "parsed_log": parsed_data,
            "regression_analysis": regression_data,
            "root_cause_analysis": rootcause_data,
        },
        json_path,
    )

    return markdown_path, json_path

def build_markdown_report(parsed_data: dict, regression_data: dict, rootcause_data: dict, metadata: dict) -> str:
    
    timestamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    report = f"""
# QlogGenie Analysis Report
**Generated On:** {timestamp}
---

## Build Information

**SI Name:** {metadata.get("si_name", "N/A")}
**Build ID:** {metadata.get("build_id", "N/A")}
**Branch:** {metadata.get("branch", "N/A")}

## Parsed Boot Log

**Boot Status:** {parsed_data.get("boot_status")}
**Boot Time:** {parsed_data.get("boot_time")} seconds
**Errors:** {parsed_data.get("error_count")}
**Warnings:** {parsed_data.get("warning_count")}

---

## Regression Analysis

**Regression Detected:** {regression_data.get("regression_detected")}
**Confidence:** {regression_data.get("confidence")}%
**Severity:** {regression_data.get("severity")}
**Affected Subsystem:** {regression_data.get("affected_subsystem")}

**Summary**
{regression_data.get("summary")}

### Recommendation
{regression_data.get("recommendation")}

---

### New Failures

"""
    for failure in regression_data.get("new_failures", []):
        report += f"- {failure}\n"
    
    report += "\n\n### Resolved Failures\n\n"

    resolved = regression_data.get("resolved_failures", [])

    if resolved:
        for failure in resolved:
            report += f"- {failure}\n"
    else:
        report += "None\n"

    report += "\n---\n"

    report += """

### Missing Boot Markers

"""

    missing = regression_data.get("missing_boot_markers", [])

    if missing:
        for marker in missing:
            report += f"- {marker}\n"
    else:
        report += "None\n"

    report += """

### New Boot Markers

"""

    new_markers = regression_data.get("new_boot_markers", [])

    if new_markers:
        for marker in new_markers:
            report += f"- {marker}\n"
    else:
        report += "None\n"

    report += "\n---\n"

    report += """

## Root Cause Analysis

"""

    report += f"""
### Executive Summary

{rootcause_data.get("executive_summary")}

### Probable Root Cause

{rootcause_data.get("probable_root_cause")}

### Impact

{rootcause_data.get("impact")}

### Supporting Evidence

"""

    for evidence in rootcause_data.get("supporting_evidence",[]):
        report += f"- {evidence}\n"

    report += "\n### Investigation Steps\n"

    for step in rootcause_data.get("investigation_steps",[]):
        report += f"- {step}\n"

    report += f"""

---

## Recommended Severity

{rootcause_data.get("recommended_severity")}

---

## AI Confidence

{rootcause_data.get("confidence")}%

"""

    return report


def save_markdown(markdown: str, file_path: Path):
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(markdown)

def save_json(data: dict, file_path: Path):
    with open(file_path,"w",encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)
