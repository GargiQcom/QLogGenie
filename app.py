"""
Boot Regression Detector

Part 1 : Streamlit UI
Part 2 : Upload validation + Parsing
Part 3 : Regression + Root Cause
Part 4 : Dashboard
Part 5 : Report Generation + Downloads

Author: Gargi Misra
"""

from pathlib import Path
import streamlit as st
from config.settings import (
    APP_TITLE,
    APP_ICON,
    PAGE_LAYOUT,
    BASELINE_FOLDER,
    CURRENT_FOLDER,
)
from utils.file_handler import (
    create_project_folders,
    is_allowed_file,
    is_valid_file_size,
    save_uploaded_file,
    load_text_file,
)
from services.parser import parse_boot_log
from services.comparator import compare_boot_logs
from services.rootcause import analyze_root_cause
from services.report_generator import generate_reports

# ==========================================================
# Streamlit Page Configuration
# ==========================================================

st.set_page_config(
    page_title=APP_TITLE,
    page_icon=APP_ICON,
    layout=PAGE_LAYOUT,
    initial_sidebar_state="expanded",
)

create_project_folders()

# ==========================================================
# Session State Initialization
# ==========================================================

DEFAULT_SESSION_STATE = {
    "baseline_uploaded": False,
    "current_uploaded": False,
    "baseline_path": None,
    "current_path": None,
    "parsed_baseline": None,
    "parsed_current": None,
    "regression": None,
    "rootcause": None,
    "markdown_report": None,
    "json_report": None,
}

def initialize_session_state():
    for key, value in DEFAULT_SESSION_STATE.items():
        if key not in st.session_state:
            st.session_state[key] = value

initialize_session_state()

# ==========================================================
# Header
# ==========================================================

st.title("🛡️ QlogGenie")
st.caption("AI Powered Linux Boot Regression Detector")

st.divider()

# ==========================================================
# Sidebar
# ==========================================================

with st.sidebar:
    st.header("Project")
    st.markdown("""
        QlogGenie analyzes Linux boot logs using AI.
        Workflow:
        1. Upload Logs
        2. AI Parsing
        3. Regression Detection
        4. Root Cause Analysis
        5. Generate Reports
    """)

    st.divider()

    st.subheader("Supported Files")
    st.write("• .log")
    st.write("• .txt")

    st.divider()

    st.subheader("Status")

    baseline_status = ("✅ Uploaded" if st.session_state.baseline_uploaded else "❌ Not Uploaded")
    current_status = ("✅ Uploaded" if st.session_state.current_uploaded else "❌ Not Uploaded")
    st.write(f"Baseline Log : {baseline_status}")
    st.write(f"Current Log : {current_status}")

# ==========================================================
# Validate Uploaded File
# ==========================================================

def validate_uploaded_file(uploaded_file) -> bool:

    if uploaded_file is None:
        return False

    if not is_allowed_file(uploaded_file.name):
        st.error(
            "Unsupported file type.\n\n"
            "Allowed extensions: .txt or .log"
        )
        return False

    if not is_valid_file_size(uploaded_file):
        st.error("File exceeds maximum allowed size.")
        return False

    return True

# ==========================================================
# File Upload Section
# ==========================================================

st.header("📂 Upload Boot Logs")
col1, col2 = st.columns(2)

# ----------------------------------------------------------
# Baseline Upload
# ----------------------------------------------------------

with col1:

    st.subheader("Baseline Boot Log")

    baseline_file = st.file_uploader(
        label="Upload Baseline Log",
        type=["log", "txt"],
        key="baseline_uploader",
        help="Upload a known-good boot log.",
    )

    if baseline_file:
        if validate_uploaded_file(baseline_file):
            st.success("Baseline log selected.")
            st.write(f"Filename : {baseline_file.name}")
            st.write(f"Size : {baseline_file.size / 1024:.2f} KB")

# ----------------------------------------------------------
# Current Upload
# ----------------------------------------------------------

with col2:

    st.subheader("Current Boot Log")

    current_file = st.file_uploader(
        label="Upload Current Log",
        type=["log", "txt"],
        key="current_uploader",
        help="Upload the boot log to analyze.",
    )

    if current_file:
        if validate_uploaded_file(current_file):
            st.success("Current log selected.")
            st.write(f"Filename : {current_file.name}")
            st.write(f"Size : {current_file.size / 1024:.2f} KB")

st.divider()

# ==========================================================
# Optional dmesg Upload
# ==========================================================

st.header("📑 Optional dmesg Log")

dmesg_file = st.file_uploader(
    label="Upload dmesg Log (Optional)",
    type=["log", "txt"],
    key="dmesg_uploader",
    help="Optional diagnostic log.",
)

if dmesg_file:
    if validate_uploaded_file(dmesg_file):
        st.success("dmesg log selected.")
        st.write(f"Filename : {dmesg_file.name}")
        st.write(f"Size : {dmesg_file.size / 1024:.2f} KB")

st.divider()

# ==========================================================
# Build Information
# ==========================================================

st.header("📝 Build Information")

col1, col2, col3 = st.columns(3)

with col1:
    si_name = st.text_input("SI Name")
with col2:
    build_id = st.text_input("Build ID")
with col3:
    branch = st.text_input("Branch")

st.divider()

# ==========================================================
# Analysis Section
# ==========================================================

st.header("🚀 Analysis")
st.info("Upload both boot logs and click Analyze to start AI analysis.")
analyze_button = st.button("Analyze Boot Logs", type="primary", use_container_width=True,)

# ==========================================================
# Upload Validation
# ==========================================================

if analyze_button:
    if baseline_file is None:
        st.error("Please upload the Baseline Boot Log.")
        st.stop()
    if current_file is None:
        st.error("Please upload the Current Boot Log.")
        st.stop()
    if not validate_uploaded_file(baseline_file):
        st.stop()
    if not validate_uploaded_file(current_file):
        st.stop()

    # ------------------------------------------------------
    # Save Uploaded Files
    # ------------------------------------------------------

    try:
        baseline_path = save_uploaded_file(baseline_file, BASELINE_FOLDER)
        current_path = save_uploaded_file(current_file, CURRENT_FOLDER)
    except Exception as exc:
        st.error(f"Failed to save uploaded files.\n\n{exc}")
        st.stop()

    # ------------------------------------------------------
    # Update Session State
    # ------------------------------------------------------

    st.session_state.baseline_uploaded = True
    st.session_state.current_uploaded = True
    st.session_state.baseline_path = baseline_path
    st.session_state.current_path = current_path

    # Store build information
    st.session_state.si_name = si_name
    st.session_state.build_id = build_id
    st.session_state.branch = branch

    # ------------------------------------------------------
    # Progress Indicator
    # ------------------------------------------------------

    progress = st.progress(0)
    status = st.empty()
    status.info("Reading uploaded boot logs...")
    progress.progress(10)

    # ------------------------------------------------------
    # Read Boot Logs
    # ------------------------------------------------------

    try:
        baseline_text = load_text_file(baseline_path)
        current_text = load_text_file(current_path)
    except Exception as exc:
        st.error(f"Unable to read uploaded logs.\n\n{exc}")
        st.stop()
    progress.progress(30)
    status.info("Boot logs loaded successfully.")

    # ------------------------------------------------------
    # Start AI Parsing
    # ------------------------------------------------------

    with st.spinner("AI is parsing the baseline boot log..."):
        progress.progress(40)
        try:
            baseline_result = parse_boot_log(baseline_text)
        except Exception as exc:
            st.error(f"Baseline parsing failed.\n\n{exc}")
            st.stop()
    progress.progress(60)
    status.success("Baseline boot log parsed successfully.")

    with st.spinner("AI is parsing the current boot log..."):
        progress.progress(70)
        try:
            current_result = parse_boot_log(current_text)
        except Exception as exc:
            st.error(f"Current boot log parsing failed.\n\n{exc}")
            st.stop()
    progress.progress(90)
    status.success("Current boot log parsed successfully.")

    # ------------------------------------------------------
    # Store Parsed Results
    # ------------------------------------------------------

    st.session_state.parsed_baseline = baseline_result
    st.session_state.parsed_current = current_result
    progress.progress(100)
    status.success("Boot log parsing completed successfully.")
    st.success("AI parsing completed successfully.")

    progress.empty()
    status.empty()

    st.divider()

    # ------------------------------------------------------
    # Parsed Results Preview
    # ------------------------------------------------------

    st.header("📄 Parsed Boot Logs")

    baseline_tab, current_tab = st.tabs(["Baseline","Current",])

    with baseline_tab:
        st.subheader("Baseline Boot Log")
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Boot Status",baseline_result.get("boot_status","Unknown"))
        with col2:
            st.metric("Boot Time (seconds)",baseline_result.get("boot_time","N/A"))
        with col3:
            st.metric("Errors",baseline_result.get("error_count",0))
        with col4:
            st.metric("Warnings",baseline_result.get("warning_count",0))

        with st.expander("Boot Markers",expanded=False,):
            markers = baseline_result.get("boot_markers",[])
            if markers:
                for marker in markers:
                    st.write(f"• {marker}")
            else:
                st.info("No boot markers found.")

        with st.expander("Detected Events",expanded=False,):
            events = baseline_result.get("events",[])
            if events:
                st.json(events)
            else:
                st.info("No significant events detected.")

    with current_tab:
        st.subheader("Current Boot Log")
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Boot Status",current_result.get("boot_status","Unknown"))
        with col2:
            st.metric("Boot Time (seconds)",current_result.get("boot_time","N/A"))
        with col3:
            st.metric("Errors",current_result.get("error_count",0))
        with col4:
            st.metric("Warnings",current_result.get("warning_count",0))

        with st.expander("Boot Markers",expanded=False):
            markers = current_result.get("boot_markers",[])
            if markers:
                for marker in markers:
                    st.write(f"• {marker}")
            else:
                st.info("No boot markers found.")

        with st.expander("Detected Events",expanded=False):
            events = current_result.get("events",[])
            if events:
                st.json(events)
            else:
                st.info("No significant events detected.")

    st.divider()

    st.success("✅ Boot logs parsed successfully.\n\n")

    # ==========================================================
    # Regression Analysis
    # ==========================================================

    progress = st.progress(0)
    status = st.empty()

    status.info("Running regression analysis...")
    progress.progress(25)

    with st.spinner("Comparing baseline and current boot logs..."):
        try:
            regression_result = compare_boot_logs(baseline_result,current_result,)
        except Exception as exc:
            st.error(f"Regression analysis failed.\n\n{exc}")
            st.stop()

    st.session_state.regression = regression_result

    progress.progress(50)
    status.success("Regression analysis completed.")

    # ==========================================================
    # Root Cause Analysis
    # ==========================================================

    status.info("Performing AI root cause analysis...")
    progress.progress(70)

    with st.spinner("Analyzing root cause..."):
        try:
            rootcause_result = analyze_root_cause(baseline_result,current_result,regression_result,)
        except Exception as exc:
            st.error(f"Root cause analysis failed.\n\n{exc}")
            st.stop()

    st.session_state.rootcause = rootcause_result

    progress.progress(100)
    status.success("Root cause analysis completed.")

    st.divider()

    st.header("📝 Build Information")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("SI Name", st.session_state.si_name)
    with col2:
        st.metric("Build ID", st.session_state.build_id)
    with col3:
        st.metric("Branch", st.session_state.branch)

    st.divider()

    st.header("📊 Regression Analysis")

    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric("Regression","🔴 Yes" if regression_result["regression_detected"] else "🟢 No")
    with col2:
        st.metric("Confidence",f'{regression_result["confidence"]}%')
    with col3:
        st.metric("Severity",regression_result["severity"])
    with col4:
        st.metric("Subsystem",regression_result["affected_subsystem"])
    with col5:
        st.metric("Boot Time Δ",f'{regression_result["boot_time_difference_seconds"]} sec')
    

    st.write("### Summary")
    st.info(regression_result["summary"])
    st.write("### Recommendation")
    st.success(regression_result["recommendation"])

    with st.expander("New Failures"):
        if regression_result["new_failures"]:
            for item in regression_result["new_failures"]:
                st.write(f"• {item}")
        else:
            st.success("No new failures.")

    with st.expander("Resolved Failures"):
        if regression_result["resolved_failures"]:
            for item in regression_result["resolved_failures"]:
                st.write(f"• {item}")
        else:
            st.success("None")

    with st.expander("Missing Boot Markers"):
        if regression_result["missing_boot_markers"]:
            for item in regression_result["missing_boot_markers"]:
                st.write(f"• {item}")
        else:
            st.success("None")

    with st.expander("New Boot Markers"):
        if regression_result["new_boot_markers"]:
            for item in regression_result["new_boot_markers"]:
                st.write(f"• {item}")
        else:
            st.success("None")

    st.divider()

    st.header("🧠 Root Cause Analysis")

    st.subheader("Executive Summary")
    st.write(rootcause_result["executive_summary"])

    st.subheader("Probable Root Cause")
    st.warning(rootcause_result["probable_root_cause"])

    st.subheader("Impact")
    st.write(rootcause_result["impact"])

    st.subheader("Supporting Evidence")

    for item in rootcause_result["supporting_evidence"]:
        st.write(f"• {item}")

    st.subheader("Investigation Steps")

    for item in rootcause_result["investigation_steps"]:
        st.write(f"• {item}")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Recommended Severity",rootcause_result["recommended_severity"],)
    with col2:
        st.metric("AI Confidence",f'{rootcause_result["confidence"]}%')

    st.divider()

    st.header("📄 Generate Reports")

    metadata = {
        "si_name": st.session_state.si_name,
        "build_id": st.session_state.build_id,
        "branch": st.session_state.branch,
    }

    with st.spinner("Generating reports..."):
        md_path, json_path = generate_reports(current_result, regression_result, rootcause_result, metadata)

    st.session_state.markdown_report = md_path
    st.session_state.json_report = json_path

    st.success("Reports generated successfully.")
    st.balloons()

    col1, col2 = st.columns(2)

    with col1:
        with open(md_path, "rb") as file:
            st.download_button("⬇ Download Markdown Report", data=file, file_name=md_path.name, mime="text/markdown", use_container_width=True)
    with col2:
        with open(json_path, "rb") as file:
            st.download_button("⬇ Download JSON Report", data=file, file_name=json_path.name, mime="application/json",use_container_width=True)