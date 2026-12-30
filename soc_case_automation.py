import splunklib.client as client
from splunklib.results import ResultsReader
from getpass import getpass
from datetime import datetime

# Connect to Splunk
print("Connecting to Splunk...")

username = input("Enter Splunk username: ")
password = getpass("Enter Splunk password: ")

service = client.connect(
    host="127.0.0.1",
    port=8089,
    username=username,
    password=password,
    scheme="https",
    verify=False
)

print("Successfully connected to Splunk!")

# Brute-force detection search
search_query = '''
search index=* sourcetype="WinEventLog:Security" EventCode=4625 Source_Network_Address!="-"
| eval Account_Name=if(isnull(Account_Name) OR Account_Name="-","Unknown",Account_Name)
| bin _time span=5m
| stats count as failed_attempts by _time Source_Network_Address Account_Name
| where failed_attempts >= 10
| eval severity="High"
| table _time Source_Network_Address Account_Name failed_attempts severity
'''

print("Running brute-force detection search...")

# Execute the search
job = service.jobs.oneshot(
    search_query,
    output_mode="xml"
)

# Read search results
reader = ResultsReader(job)

incidents = []

for result in reader:
    if isinstance(result, dict):
        incidents.append(result)

# Generate incident report
report = []

report.append("# SOC Incident Report")
report.append("")
report.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
report.append("")
report.append("## Detection Summary")
report.append("")
report.append("Detection: Potential Brute-Force Attack")
report.append("Rule: 10 or more failed login attempts within 5 minutes")
report.append("")

if incidents:

    for incident in incidents:

        timestamp = incident.get("_time", "N/A")
        source_ip = incident.get("Source_Network_Address", "Unknown")
        account = incident.get("Account_Name", "Unknown")
        attempts = incident.get("failed_attempts", "0")
        severity = incident.get("severity", "High")

        report.append("## Detected Incident")
        report.append("")
        report.append(f"- **Timestamp:** {timestamp}")
        report.append(f"- **Source IP:** {source_ip}")
        report.append(f"- **Target Account:** {account}")
        report.append(f"- **Failed Attempts:** {attempts}")
        report.append(f"- **Severity:** {severity}")
        report.append("")

        report.append("### Recommended Response Steps")
        report.append("")
        report.append("1. Investigate the source IP address.")
        report.append("2. Review additional authentication activity.")
        report.append("3. Verify whether the targeted account is legitimate.")
        report.append("4. Consider temporarily disabling or locking the account if necessary.")
        report.append("5. Block the source IP if malicious activity is confirmed.")
        report.append("")

else:
    report.append("No brute-force activity detected.")
    report.append("")

# Save report to Markdown file
with open("incident_report.md", "w", encoding="utf-8") as file:
    file.write("\n".join(report))

print("Detection search completed.")
print(f"{len(incidents)} incident(s) found.")
print("Incident report generated: incident_report.md")
