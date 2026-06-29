# QLogGenie

**AI-Powered Boot Log Analysis, Regression Detection & Root Cause Analysis**

QLogGenie is an AI-assisted tool that automates Linux/Android boot log analysis by comparing baseline and current boot logs, detecting regressions, identifying probable root causes, and generating detailed analysis reports.

Designed for embedded Linux, Android, and firmware development workflows, it helps engineers significantly reduce the time required to investigate boot failures and regressions.

---

## Features

* Upload baseline and current boot logs
* AI-powered boot log parsing
* Automatic boot status extraction
* Boot time analysis
* Error and warning detection
* Boot regression comparison
* Detection of:
  * New failures
  * Resolved failures
  * Missing boot markers
  * New boot markers
* AI-generated root cause analysis
* Investigation recommendations
* Severity classification
* Confidence scoring
* Markdown report generation
* JSON report generation
* Interactive Streamlit dashboard

---

## Tech Stack

* Python 3.11+
* Streamlit
* Qgenie
* JSON
* Markdown

---

## Project Structure

```text
QLogGenie/
│
├── app.py
├── config/
│   └── settings.py
│
├── services/
│   ├── parser.py
│   ├── comparator.py
│   ├── rootcause.py
│   ├── report_generator.py
│   └── validator.py
│
├── requirements.txt
├── README.md
├── .env
```

---

## Workflow

```text
Upload Logs
      │
      ▼
Validation
      │
      ▼
AI Boot Log Parsing
      │
      ▼
Regression Comparison
      │
      ▼
Root Cause Analysis
      │
      ▼
Markdown & JSON Reports
```

---

## Installation

Clone the repository

```bash
https://github.com/GargiQcom/QLogGenie.git
```

Move into the project directory

```bash
cd QLogGenie
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment

Windows

```bash
venv\Scripts\activate
```

Linux/macOS

```bash
source venv/bin/activate
```

Install Qgenie SDK

```bash
pip install qgenie-sdk -i https://devpi.qualcomm.com/qcom/dev/+simple --trusted-host devpi.qualcomm.com
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Configuration

Create a `.env` file in the project root.

Example

```env
QGENIE_API_KEY=your_api_key_here
```

---

## Running the Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## Input

The application requires two boot log files:

* Baseline Boot Log
* Current Boot Log

Supported formats:

* `.txt`
* `.log`

---

## Output

The application provides:

* Boot log summary
* Boot metrics
* Regression analysis
* Root cause analysis
* AI recommendations
* Downloadable Markdown report
* Downloadable JSON report

---

## Generated Reports

Each generated report includes:

* Build Information
* Generation Timestamp
* Parsed Boot Log Summary
* Regression Analysis
* Recommendation
* New Failures
* Resolved Failures
* Missing Boot Markers
* New Boot Markers
* Root Cause Analysis
* Supporting Evidence
* Investigation Steps
* Recommended Severity
* AI Confidence

---

## Use Cases

* Linux boot debugging
* Android boot analysis
* Embedded systems validation
* Firmware regression detection
* Kernel boot issue investigation
* Continuous Integration (CI) regression analysis
* Software Integration (SI) testing

---

## Future Enhancements

* Adding as a feature to Axiom
* Log comparison for multiple testcases
* HTML/PDF report generation

---

## License

This project is intended for educational and demonstration purposes.

---

## Author

Developed by **Gargi Misra**
