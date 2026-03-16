# OPNsense cPanel Firewall Rules

Scripts to automate creation and removal of cPanel-required firewall rules on OPNsense via the firewall filter API.

## Overview

- **build_rules.py** — Adds pass rules for the standard cPanel/WHM ports (web, mail, FTP, MySQL, cPanel/WHM, webmail, etc.) to a given interface, targeting a specific host.
- **cleanup.py** — Removes all rules from the firewall filter automation database and applies the change.

## Requirements

- Python 3
- `requests` (and its dependency `urllib3`)

```bash
pip install requests
```

## Configuration

### build_rules.py

Edit the config block at the top:

| Variable      | Description |
|---------------|-------------|
| `URL`         | OPNsense API base for firewall filter (e.g. `https://FIREWALL_HOST/api/firewall/filter`) |
| `AUTH`        | Tuple of `(API_KEY, API_SECRET)` for OPNsense API authentication |
| `HOSTNAME`    | Label used in rule descriptions (e.g. server hostname) |
| `TARGET_IP`   | Destination IP for the rules (the cPanel server) |
| `INTERNAL_IF` | Interface to attach the rules to (e.g. `wan`) |

Rules are created for HTTP (80), HTTPS (443), DNS (53), FTP (20/21), SSH (22), mail (25/465/587, 110/995, 143/993), cPanel (2082/2083), WHM (2086/2087/2089), Webmail (2095/2096), WebDisk (2077/2078), CalDAV (2079/2080), MySQL (3306), spam tools (2703/6277/24441), and passive FTP (49152:65535).

### cleanup.py

Edit the config block:

| Variable   | Description |
|------------|-------------|
| `API_KEY`  | OPNsense API key |
| `API_SECRET` | OPNsense API secret |
| `BASE_URL` | Same firewall filter API base as in build_rules (e.g. `https://FIREWALL_HOST/api/firewall/filter`) |

**Warning:** Cleanup deletes **all** rules returned by the filter API for that instance. Use only on a firewall (or rule set) dedicated to this automation, or adjust the script to delete only rules matching your criteria.

## Usage

1. Enable the OPNsense API and create an API key with access to the firewall filter. Point the scripts at your firewall host and set `AUTH` / `API_KEY` / `API_SECRET` accordingly.
2. In **build_rules.py**, set `HOSTNAME`, `TARGET_IP`, and `INTERNAL_IF` for the cPanel server and interface.
3. Run the build script:

   ```bash
   python build_rules.py
   ```

4. To remove all rules managed by this API (e.g. for teardown or testing), run:

   ```bash
   python cleanup.py
   ```

After changes, the scripts call the firewall apply endpoint; you may need to refresh the firewall page in the OPNsense UI.

## API and TLS

The scripts use `verify=False` for HTTPS. For production, use a valid certificate on the OPNsense host or point `requests` at a CA bundle so API traffic is verified.
