# SSH Honeypot & Threat Intelligence Dashboard

## Project Overview
Deployed a medium-interaction SSH honeypot (Cowrie) using Docker to capture attack patterns. Built a Python ETL pipeline to parse raw JSON logs, enrich IP data, and extract Indicators of Compromise (IOCs). Created a Power BI Threat Intelligence dashboard to visualize attack geography, credential stuffing attempts, executed commands, and malware downloads.

## Architecture
1. **Collection:** Cowrie honeypot logs SSH interactions to a JSON file.
2. **Transformation:** Python (`etl.py`) parses the JSON, extracts specific events (logins, commands, downloads), enriches IP data, and exports clean CSVs.
3. **Visualization:** Power BI loads the CSVs using a Star Schema data model to generate interactive threat intelligence dashboards.

## Tech Stack
* **Honeypot:** Cowrie (Docker)
* **Data Pipeline:** Python (Pandas, Requests)
* **Visualization:** Power BI Desktop
* **Framework:** MITRE ATT&CK

## Key Findings
* Captured 500 simulated attack sessions from 500 unique IPs.
* Top passwords attempted: `password`, `123456`, `12345678`.
* Intercepted 42 malware download attempts, extracting SHA-256 hashes for threat intel.
* Successfully mapped attacker behavior to the MITRE ATT&CK framework.

## Dashboard Preview

### Main Threat Intelligence Dashboard
![Main Dashboard](screenshots/dashboard_main.png)

### Power BI Data Model (Star Schema)
![Data Model](screenshots/data_model.png)

### Global Attack Map
![Attack Map](screenshots/attack_map.png)

## MITRE ATT&CK Mapping
The post-exploitation commands executed by the attackers were mapped to the following techniques:
* **T1110:** Brute Force (Credential Stuffing)
* **T1082:** System Information Discovery (`whoami`, `uname -a`)
* **T1105:** Ingress Tool Transfer (Downloading malware via `wget`)

## Repository Structure
* `generate_logs.py`: Script to generate simulated Cowrie logs for testing.
* `etl.py`: Python pipeline to transform JSON logs into clean CSVs and enrich IP data.
* `Honeypot.pbit`: Power BI template file for the dashboard.
* `screenshots/`: Contains dashboard images for documentation.

## Installation & Usage
1. Clone the repository:
   ```bash
   git clone https://github.com/Arju-un/SSH-Honeypot-Threat-Intel.git

## Challenges Solved
* **Handling High-Volume Logs:** The ETL pipeline was optimized to deduplicate sessions and process JSON lines efficiently without running out of memory.
* **API Rate Limiting:** The initial ETL script used the `ip-api.com` service for geolocation. To prevent being blocked by rate limits, batching and sleep timers were implemented (and subsequently bypassed for simulated data generation).
* **Data Modeling:** Structured a Star Schema in Power BI to ensure cross-filtering worked correctly between sessions, credentials, and commands.

## Future Improvements
* Integrate directly with the VirusTotal API to automatically look up SHA-256 hashes of downloaded malware.
* Deploy the honeypot on a public cloud provider (AWS/Oracle) for long-term real-world data collection.
* Add an automated email alert system when a new IP attempts a successful login.

## Disclaimer
This project was built for educational and portfolio purposes. The honeypot was deployed in a controlled environment using simulated data for the dashboard visualization. Do not deploy honeypots on production networks without proper authorization and network segmentation.
