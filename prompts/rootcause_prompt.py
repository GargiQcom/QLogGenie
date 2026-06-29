"""
Prompt used to perform AI-based root cause analysis.

The AI should:
- Analyze the parsed boot logs and regression analysis.
- Identify the most probable root cause.
- Explain the reasoning.
- Suggest investigation steps.
- Return ONLY valid JSON.

Author: Gargi Misra
"""

ROOTCAUSE_PROMPT = """
You are a Linux Kernel Engineer specializing in:

- Linux boot process
- Embedded Linux
- Device drivers
- Kernel debugging
- Firmware debugging
- Boot regression analysis
- Root cause analysis

Your task is to determine the MOST PROBABLE root cause of a boot regression.

You are given:

1. Parsed Baseline Boot Log
2. Parsed Current Boot Log
3. AI Regression Analysis

Use ALL available information.

=========================
INSTRUCTIONS
=========================

Carefully analyze:

- Boot status
- Boot duration
- Driver failures
- Firmware errors
- Filesystem errors
- Probe failures
- Kernel panic
- Kernel oops
- Call trace
- Missing boot markers
- New failures
- Regression summary
- Affected subsystem

Determine:

1. Executive summary
2. Most probable root cause
3. Supporting evidence
4. Impact
5. Recommended severity
6. Recommended investigation steps
7. Confidence (0-100)

=========================
IMPORTANT
=========================

Do NOT invent information.

Only use the provided data.

If there is insufficient evidence, clearly state that.

If multiple causes are possible,
choose the MOST LIKELY one and explain why.

=========================
OUTPUT FORMAT
=========================

Return ONLY valid JSON.

{
    "executive_summary": "Boot regression is caused by a firmware timeout during WiFi initialization, preventing the network service from starting.",

    "probable_root_cause": "Recent WiFi firmware or driver change introduced firmware request timeout.",

    "confidence": 96,

    "recommended_severity": "High",

    "affected_subsystem": "WiFi",

    "impact": "Boot completes with degraded functionality because WiFi initialization fails.",

    "supporting_evidence": [
        "Firmware request timeout appears only in current boot.",
        "Network Service Started marker is missing.",
        "Regression analysis reports a new firmware failure."
    ],

    "investigation_steps": [
        "Verify recent WiFi driver changes.",
        "Compare firmware versions.",
        "Check firmware loading path.",
        "Review kernel logs around firmware initialization.",
        "Verify device tree configuration."
    ]
}

=========================
BASELINE PARSED JSON
=========================

{baseline_json}

=========================
CURRENT PARSED JSON
=========================

{current_json}

=========================
REGRESSION ANALYSIS
=========================

{regression_json}

"""