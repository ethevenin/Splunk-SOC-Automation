# Splunk SOC Automation

A hands-on Security Operations Center (SOC) lab that uses Splunk Enterprise and Python to identify repeated Windows failed logon attempts and automatically create an incident report. The project demonstrates basic security log collection, SIEM detection, alert triage, and Python-based automation.

## Project overview

The goal of this project was to build a small SOC workflow that can identify potential brute-force activity against a Windows system and produce a report that an analyst can review.

The workflow collects Windows Security events in Splunk, searches for repeated failed logons, and uses a Python script to retrieve matching detection results and generate a Markdown incident report.

**Main capabilities:**
- Collect and search Windows Security event logs in Splunk.
- Identify failed logon activity using Windows Event ID **4625**.
- Detect 10 or more failed logon attempts from the same source IP and account within a five-minute window.
- Use Python and the Splunk SDK to query Splunk for detection results.
- Generate an incident report with alert details and recommended response steps.

## Lab environment

| Component | Purpose |
|---|---|
| Windows 10 Pro | Target system and source of Windows Security events |
| Splunk Enterprise | SIEM used to ingest, search, and detect suspicious activity |
| Kali Linux | Used to generate controlled failed-login test activity |
| Python | Runs the incident-triage automation |
| Splunk SDK for Python | Allows the Python script to communicate with Splunk |

The Windows and Kali systems were connected over the local network for the lab exercise. This was a controlled environment used for testing and learning.

## Detection logic

The detection focuses on Windows Security Event ID **4625**, which records a failed logon attempt.

The Splunk search groups failed logon events into five-minute windows and checks the source IP address and account name. When the number of failed attempts reaches **10 or more** within that window, the activity is identified as a high-severity alert for review.

The detection output includes:
- Time window of the activity
- Source IP address
- Account name
- Number of failed attempts
- Severity

This threshold is a lab rule for demonstrating detection. In a production environment, thresholds should be tuned to the organization's normal activity and false-positive rate.

## Repository structure

```text
Splunk-SOC-Automation/
├── screenshots/
│   ├── 01-windows-security-log-configuration.png
│   ├── 02-splunk-event-ingestion.png
│   ├── 03-kali-windows-network-connectivity.png
│   ├── 04-failed-logon-event-4625.png
│   ├── 05-kali-failed-login-simulation.png
│   ├── 06-splunk-brute-force-detection.png
│   ├── 07-python-automation-script.png
│   ├── 08-automation-execution.png
│   └── 09-generated-incident-report.png
├── soc_case_automation.py
├── incident_report.md
└── README.md
```

**Note:** `incident_report.md` is generated when the automation script runs. Add it to the repository only after reviewing it and removing any sensitive information. The screenshots folder contains the visual evidence for the lab steps.

## How to run the scripts

1. Start the Windows 10 lab VM and make sure Splunk Enterprise is running.
2. Open a terminal or Command Prompt in the project directory.
3. Confirm that Python is installed.
4. Install the Splunk SDK version used by this lab:

   ```bash
   pip install splunk-sdk==2.1.1
   ```

5. Configure the connection settings in `soc_case_automation.py` for your local Splunk instance. The lab script connects to Splunk's management interface on `127.0.0.1:8089`. Use your own credentials and do not publish them.
6. Run the script:

   ```bash
   python soc_case_automation.py
   ```

7. Review the generated `incident_report.md` file.

The Splunk SDK version is pinned because the script uses the SDK's `ResultsReader` interface, which was compatible with the version used during this lab.

## Verification examples

The workflow was checked by confirming that:

- Windows Security events were being received and searchable in Splunk.
- Failed logon events with Event ID 4625 appeared in the event data.
- Failed-login test activity could be observed from the Kali lab system.
- The Splunk detection search returned matching activity after the threshold was reached.
- The Python script connected to Splunk and retrieved the detection results.
- The script completed and generated an incident report containing the detection details and suggested response steps.

The screenshots below document these checks in the order they were completed.

## Security notes

- This project was performed in a controlled lab environment for educational purposes.
- Do not use the test workflow against systems or accounts without authorization.
- Do not commit Splunk passwords, API keys, tokens, or other credentials to GitHub.
- Use a dedicated lab account with only the permissions needed by the script.
- Review generated reports and screenshots for usernames, IP addresses, or other information you do not want to make public.
- The detection threshold is intended for demonstration and should be tuned before any real-world deployment.

## What I learned

- How Windows Security logs can be collected and searched in a SIEM.
- How to identify failed logon activity using Event ID 4625.
- How to write a Splunk search that groups events and detects repeated failures within a time window.
- How to connect Python to Splunk using the Splunk SDK.
- How to automate the retrieval of detection results and create an incident report.
- How log collection, detection, and automation can work together in a basic SOC workflow.

## Screenshots

The `screenshots/` folder contains the evidence in workflow order.

| # | Screenshot | What it shows |
|---|---|---|
| 01 | [Windows Security log configuration]([screenshots/01-windows-security-log-configuration.png](https://github.com/ethevenin/Splunk-SOC-Automation/blob/main/01-windows-security-log-configuration.png)) | Configuring the Windows Security log source |
| 02 | [Splunk event ingestion](screenshots/02-splunk-event-ingestion.png) | Windows events appearing in Splunk |
| 03 | [Kali and Windows network connectivity](screenshots/03-kali-windows-network-connectivity.png) | Network connectivity between the lab systems |
| 04 | [Failed logon Event ID 4625](screenshots/04-failed-logon-event-4625.png) | Example failed logon event |
| 05 | [Kali failed-login simulation](screenshots/05-kali-failed-login-simulation.png) | Controlled test activity from Kali |
| 06 | [Splunk brute-force detection](screenshots/06-splunk-brute-force-detection.png) | Detection search and matching results |
| 07 | [Python automation script](screenshots/07-python-automation-script.png) | Python script used to query Splunk |
| 08 | [Automation execution](screenshots/08-automation-execution.png) | Running the automation script |
| 09 | [Generated incident report](screenshots/09-generated-incident-report.png) | The resulting Markdown incident report |

---

**Project type:** SOC / SIEM / Security Monitoring / Python Automation  
**Tools:** Splunk Enterprise, Windows 10 Pro, Kali Linux, Python, Splunk SDK
