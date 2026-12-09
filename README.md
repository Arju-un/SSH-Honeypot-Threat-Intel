# SSH Honeypot & Threat Intelligence Dashboard

## 📌 Project Overview
Deployed a medium-interaction SSH honeypot (Cowrie) using Docker to capture attack patterns. Built a Python ETL pipeline to parse raw JSON logs, enrich IP data, and extract Indicators of Compromise (IOCs). Created a Power BI Threat Intelligence dashboard to visualize attack geography, credential stuffing attempts, executed commands, and malware downloads.

## 🛠️ Tech Stack
*   **Honeypot:** Cowrie (Docker)
*   **Data Pipeline:** Python (Pandas, Requests)
*   **Visualization:** Power BI Desktop
*   **Framework:** MITRE ATT&CK

## 📊 Key Findings
*   Captured 500 attack sessions from 500 unique IPs.
*   Top passwords attempted: `password`, `123456`, `12345678`.
*   Mapped attacker behavior to MITRE ATT&CK (T1110 Brute Force, T1105 Ingress Tool Transfer).

## 📸 Dashboard Preview

### Main Threat Intelligence Dashboard
![Main Dashboard](screenshots/dashboard_main.png)

### Power BI Data Model (Star Schema)
![Data Model](screenshots/data_model.png)

### Global Attack Map
![Attack Map](screenshots/attack_map.png)

## 📁 Repository Structure
*   `generate_logs.py`: Script to generate simulated Cowrie logs for testing.
*   `etl.py`: Python pipeline to transform JSON logs into clean CSVs.
*   `Honeypot_Threat_Intel.pbix`: Power BI dashboard file.
*   `Threat_Intel_Report.pdf`: 2-page detailed analysis report.
*   `screenshots/`: Contains dashboard images for documentation.
