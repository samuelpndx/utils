import requests
import re
from urllib.parse import urljoin
from bs4 import BeautifulSoup

def get_tidal_client_ids():
    base_url = "https://listen.tidal.com/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    print(f"Fetching {base_url}...")
    try:
        response = requests.get(base_url, headers=headers)
        response.raise_for_status()
    except Exception as e:
        print(f"Error accessing the page: {e}")
        return

    soup = BeautifulSoup(response.text, 'html.parser')
    scripts = [urljoin(base_url, s['src']) for s in soup.find_all('script') if s.get('src')]
    
    # Adding common paths that might not be in the initial HTML
    scripts.extend([
        urljoin(base_url, "manifest.js"),
        urljoin(base_url, "vendor.js"),
        urljoin(base_url, "main.js")
    ])

    # Regex for Client ID (usually 16+ alphanumeric characters)
    # Looking for common patterns like clientId: "...", or strings of 16-40 chars
    client_id_patterns = [
        re.compile(r'clientId\s*[:=]\s*["\']([a-zA-Z0-9]{16,40})["\']'),
        re.compile(r'client_id\s*[:=]\s*["\']([a-zA-Z0-9]{16,40})["\']'),
        re.compile(r'["\']([a-zA-Z0-9]{16})["\']') # Generic
    ]

    found_ids = set()

    for script_url in scripts:
        print(f"Analyzing script: {script_url}")
        try:
            res = requests.get(script_url, headers=headers, timeout=10)
            if res.status_code == 200:
                content = res.text
                for pattern in client_id_patterns:
                    matches = pattern.findall(content)
                    for match in matches:
                        # Filter strings that look like valid IDs (mix of numbers, lower and uppercase)
                        if any(c.isdigit() for c in match) and any(c.islower() for c in match) and any(c.isupper() for c in match):
                             found_ids.add(match)
        except Exception as e:
            continue

    if found_ids:
        print("\nPossible Client IDs found:")
        for cid in found_ids:
            print(f"- {cid}")
    else:
        print("\nNo obvious Client IDs found in public scripts.")

if __name__ == "__main__":
    get_tidal_client_ids()
