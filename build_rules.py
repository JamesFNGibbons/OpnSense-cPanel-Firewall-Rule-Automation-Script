import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# --- CONFIG ---
URL = "https://FIREWALL_HOST/api/firewall/filter"
AUTH = ("API_KEY", "API_SECRET")

HOSTNAME = "HOSTNAME"
TARGET_IP = "TARGET_IP"
INTERNAL_IF = "wan"

PORT_MAP = [
    ("80", "tcp", "HTTP"), ("443", "tcp", "HTTPS"),
    ("53", "udp", "DNS-UDP"), ("53", "tcp", "DNS-TCP"),
    ("20", "tcp", "FTP-Data"), ("21", "tcp", "FTP-Control"), ("22", "tcp", "SSH"),
    ("25", "tcp", "SMTP"), ("465", "tcp", "SMTPS"), ("587", "tcp", "Submission"),
    ("110", "tcp", "POP3"), ("995", "tcp", "POP3S"), ("143", "tcp", "IMAP"), ("993", "tcp", "IMAPS"),
    ("2082", "tcp", "cPanel-Insecure"), ("2083", "tcp", "cPanel-SSL"),
    ("2086", "tcp", "WHM-Insecure"), ("2087", "tcp", "WHM-SSL"), ("2089", "tcp", "Licensing"),
    ("2095", "tcp", "Webmail-Insecure"), ("2096", "tcp", "Webmail-SSL"),
    ("2077", "tcp", "WebDisk-Insecure"), ("2078", "tcp", "WebDisk-SSL"),
    ("2079", "tcp", "CalDAV-Insecure"), ("2080", "tcp", "CalDAV-SSL"),
    ("3306", "tcp", "MySQL"), ("2703", "tcp", "Spam-Razor"), ("6277", "tcp", "Spam-DCC"),
    ("24441", "tcp", "Spam-Pyzor"), ("49152:65535", "tcp", "Passive-FTP")
]

def add_rule(port, proto, label):
    payload = {
        "rule": {
            "enabled": "1",
            "action": "pass",
            "interface": INTERNAL_IF,
            "protocol": proto,
            "destination_net": TARGET_IP,
            "destination_port": port,
            "description": f"{HOSTNAME} - {label}",
            "log": "1"
        }
    }

    res = requests.post(f"{URL}/addRule", json=payload, auth=AUTH, verify=False)
    return res.status_code == 200

print(f"Injecting firewall rules into interface: {INTERNAL_IF}")

for p, pr, l in PORT_MAP:
    if add_rule(p, pr, l):
        print(f"Created: {l} ({p})")
    else:
        print(f"Failed: {l}")

requests.post(f"{URL}/apply", auth=AUTH, verify=False)

print("DONE. Refresh firewall rules in your browser.")
