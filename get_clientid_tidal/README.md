# Tidal Client ID Scraper

A simple Python tool to scrape and find potential Client IDs from Tidal's public web scripts.

## Description

This script fetches the main page of [Tidal](https://listen.tidal.com/) and analyzes the linked JavaScript files to find strings that match the typical pattern of a Client ID. This can be useful for developers and researchers who need to identify the client identifiers used by the web application.

## Prerequisites

- Python 3.x
- pip

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/get-clientid-tidal.git
   cd get-clientid-tidal
   ```

2. (Optional) Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Simply run the script:

```bash
python get_tidal_client_id.py
```

The script will:
- Fetch the main Tidal web page.
- Identify script URLs.
- Scan each script for patterns matching `clientId` or `client_id`.
- Print a list of potential IDs found.

## Disclaimer

This project is for educational and research purposes only. Use it responsibly and in accordance with Tidal's terms of service.

## License

[MIT](LICENSE)
