import requests
import urllib3
import json

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# --- CONFIG ---
API_KEY = "API_KEY"
API_SECRET = "API_SECRET"
BASE_URL = "https://FIREWALL_HOST/api/firewall/filter"
AUTH = (API_KEY, API_SECRET)

def purge_everything():
    print("Fetching all rules from the automation database...")

    # Retrieve all rules
    res = requests.get(f"{BASE_URL}/searchRule", auth=AUTH, verify=False)

    if res.status_code != 200:
        print(f"Error: {res.status_code}")
        return

    rules = res.json().get("rows", [])

    for rule in rules:
        uuid = rule.get("uuid")
        desc = rule.get("description", "No description")
        print(f"Deleting rule: {desc} (UUID: {uuid})")

        # Delete the rule from the automation model
        requests.post(f"{BASE_URL}/delRule/{uuid}", auth=AUTH, verify=False)

    print("Applying changes to firewall core...")
    requests.post(f"{BASE_URL}/apply", auth=AUTH, verify=False)
    print("Purge complete. All rules in the automation database are now removed.")

if __name__ == "__main__":
    purge_everything()
