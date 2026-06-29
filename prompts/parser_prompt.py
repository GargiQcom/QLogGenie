"""
Prompt used to parse Linux boot logs into structured JSON.

The AI should:
- Read the complete boot log.
- Identify important boot events.
- Return ONLY valid JSON.
- Do not include markdown or explanations.

Author: Gargi Misra
"""

PARSER_PROMPT = """
You are an expert Linux Kernel Engineer with deep knowledge of:
- Linux boot process
- Kernel initialization
- Device drivers
- Firmware loading
- Filesystems
- Embedded Linux
- Android/Linux boot logs
- dmesg analysis
- Boot regression analysis

Your task is to analyze the following Linux boot log and extract all important boot events.

=========================
INSTRUCTIONS
=========================

1. Read the complete boot log carefully.

2. Identify:
- Kernel Panic
- Kernel Oops
- Call Trace
- Driver failures
- Probe failures
- Firmware errors
- Filesystem errors
- Mount failures
- Userspace failures
- Service failures
- Boot timeouts
- Warnings
- Error messages
- Boot markers
- Boot duration (if available)

3. For every important event extract:
- event_type
- subsystem
- severity
- message
- line_number

4. Estimate overall boot status:
Possible values:
- Success
- Failed
- Partial

5. Estimate boot duration if present.
If unavailable use null.

6. Count total errors.

7. Count total warnings.

8. Return ONLY valid JSON.

Do NOT explain anything.

Do NOT wrap the JSON in markdown.

=========================
OUTPUT FORMAT
=========================

{
  "boot_status": "Success",
  "boot_time": 23.8,
  "error_count": 2,
  "warning_count": 5,
  "events": [
    {
      "event_type": "Firmware Error",
      "subsystem": "WiFi",
      "severity": "High",
      "message": "firmware request timeout",
      "line_number": 421
    }
  ],
  "boot_markers": [
    "Kernel Started",
    "Root Filesystem Mounted",
    "Userspace Started"
  ]
}

=========================
BOOT LOG
=========================

{boot_log}

"""