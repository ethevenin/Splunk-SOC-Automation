# Splunk SOC Automation

A hands-on Security Operations Center (SOC) lab that uses Splunk Enterprise and Python to detect repeated Windows failed logon attempts and generate an incident report.

## Project overview

- **Log source:** Windows Security Event Log
- **Detection:** Windows Event ID 4625 (failed logon)
- **Detection logic:** 10 or more failed logon attempts from the same source IP and account within a five-minute window
- **SIEM:** Splunk Enterprise
- **Automation:** Python with the Splunk SDK
- **Output:** Markdown incident report with alert details and recommended response steps

## Workflow

1. Configure Windows Security event logging.
2. Ingest Windows Security events into Splunk.
3. Verify connectivity between the Kali Linux and Windows lab systems.
4. Identify failed logon events (Event ID 4625).
5. Generate failed logon activity for testing.
6. Build and validate the Splunk brute-force detection search.
7. Connect Python to Splunk using the Splunk SDK.
8. Run the automation script to retrieve detection results.
9. Generate and review the incident report.

## Screenshots

The `screenshots/` folder contains the project evidence in workflow order:

| # | Screenshot |
|---|---|
| 01 | [Windows Security log configuration](screenshots/01-windows-security-log-configuration.png) |
| 02 | [Splunk event ingestion](screenshots/02-splunk-event-ingestion.png) |
| 03 | [Kali and Windows network connectivity](screenshots/03-kali-windows-network-connectivity.png) |
| 04 | [Failed logon event 4625](screenshots/04-failed-logon-event-4625.png) |
| 05 | [Kali failed-login simulation](screenshots/05-kali-failed-login-simulation.png) |
| 06 | [Splunk brute-force detection](screenshots/06-splunk-brute-force-detection.png) |
| 07 | [Python automation script](screenshots/07-python-automation-script.png) |
| 08 | [Automation execution](screenshots/08-automation-execution.png) |
| 09 | [Generated incident report](screenshots/09-generated-incident-report.png) |

## Tools used

- Splunk Enterprise
- Windows 10 Pro
- Kali Linux
- Python
- Splunk SDK for Python

## Note

This is a controlled, educational lab environment. The detection and automation are intended for learning and portfolio demonstration.
