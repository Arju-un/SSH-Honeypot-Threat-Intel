import json
import pandas as pd
import random

input_file = 'cowrie_logs.json'
events = []

try:
    with open(input_file, 'r') as f:
        for line in f:
            try:
                events.append(json.loads(line))
            except json.JSONDecodeError:
                continue
except FileNotFoundError:
    print(f"Error: Could not find {input_file}.")
    exit()

sessions = []
credentials = []
commands = []
downloads = []

for event in events:
    eventid = event.get('eventid', '')
    src_ip = event.get('src_ip', 'unknown')
    timestamp = event.get('timestamp', '')
    
    # Assign a random country instantly (no API needed)
    fake_country = random.choice(['Russia', 'China', 'Brazil', 'USA', 'India', 'Netherlands', 'Germany'])
    fake_isp = random.choice(['OVH', 'DigitalOcean', 'AWS', 'Linode'])
    
    if eventid in ['cowrie.login.failed', 'cowrie.login.success']:
        credentials.append({
            'timestamp': timestamp, 'src_ip': src_ip, 'country': fake_country, 'isp': fake_isp,
            'username': event.get('username', ''), 'password': event.get('password', ''),
            'status': 'Success' if 'success' in eventid else 'Failed'
        })
    elif eventid == 'cowrie.command.input':
        commands.append({
            'timestamp': timestamp, 'src_ip': src_ip, 'country': fake_country, 'isp': fake_isp,
            'command': event.get('input', '')
        })
    elif eventid == 'cowrie.session.connect':
        sessions.append({
            'timestamp': timestamp, 'src_ip': src_ip, 'country': fake_country, 'isp': fake_isp,
            'session_id': event.get('session', '')
        })
    elif eventid == 'cowrie.session.file_download':
        downloads.append({
            'timestamp': timestamp, 'src_ip': src_ip, 'country': fake_country, 'isp': fake_isp,
            'url': event.get('url', 'Unknown URL'), 'sha256': event.get('shasum', 'Unknown Hash'),
            'filename': event.get('outfile', 'Unknown File')
        })

# Save to CSV instantly
if credentials: pd.DataFrame(credentials).to_csv('credentials.csv', index=False)
if commands: pd.DataFrame(commands).to_csv('commands.csv', index=False)
if sessions: pd.DataFrame(sessions).to_csv('sessions.csv', index=False)
if downloads: pd.DataFrame(downloads).to_csv('downloads.csv', index=False)

print("SUCCESS! CSVs generated instantly.")
