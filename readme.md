# Random Commander

## Random Commander

This small utility picks a random Magic: The Gathering commander for you from a local Scryfall "all cards" JSON dump.

The main program is `main.py` in this repository. It expects a file named `all_cards.json` in the project root containing Scryfall's full card database (the Scryfall "all_cards" bulk JSON). The repo also includes `all_cards.json` (if present) — you can overwrite it with a fresh dump from Scryfall (instructions below).

### What this project does

-   Loads a local Scryfall bulk JSON (`all_cards.json`) containing all cards.
-   Picks (or suggests) a random commander card. The selection logic and any filters are implemented in `main.py`.

If you want to change the selection rules, open `main.py` and adjust the filtering/selection code.

### Requirements

Python 3.8+ and the packages listed in `requirements.txt`.

Note on tkinter: this project uses `tkinter` for the GUI and `ImageTk` from Pillow to display images. `tkinter` is usually provided by the system Python package and is not installed via pip on many Linux distributions. If you encounter an import error for `tkinter` or `ImageTk`, install the OS package for your distribution (examples):

-   Debian / Ubuntu:

```bash
sudo apt-get install python3-tk
```

-   Fedora / RHEL:

```bash
sudo dnf install python3-tkinter
```

-   Arch Linux:

```bash
sudo pacman -S tk
```

Pillow (the `PIL` package) and `ijson` are installed via `pip` and are included in `requirements.txt`.

### Installation

1. Create a virtual environment (recommended):

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

### Getting Scryfall data (all cards)

This project expects Scryfall's "all_cards" bulk JSON saved as `all_cards.json` in the project root. Scryfall provides a bulk API to download up-to-date card data.

Method A — using curl + jq (quick, if you have jq):

```bash
curl -s https://api.scryfall.com/bulk-data \
	| jq -r '.data[] | select(.type=="all_cards") | .download_uri' \
	| xargs curl -s -o all_cards.json
```

Method B — using Python (no jq required):

```python
import requests
r = requests.get('https://api.scryfall.com/bulk-data')
data = r.json()
url = next(item['download_uri'] for item in data['data'] if item.get('type') == 'all_cards')
resp = requests.get(url)
with open('all_cards.json', 'wb') as f:
		f.write(resp.content)

# now all_cards.json is saved in the project root
```

Place the resulting `all_cards.json` file in the same folder as `main.py` (the project root).

Note: The Scryfall all-cards file can be large (hundreds of MB). Make sure you have disk space and a stable connection.

### Usage

Run the program with the Python interpreter while the virtualenv is active and `all_cards.json` is present:

```bash
python main.py
```

If `main.py` accepts command-line options or environment variables, consult the top of `main.py` for usage notes. The script will read `all_cards.json`, apply whatever filtering logic it contains, and print or return a random commander.

### Notes and tips

-   If you want to limit suggestions to legendary creatures only (typical commander rule), update the filter in `main.py` to check for `type_line` or the `oracle_text` and `legalities` fields.
-   To refresh card data periodically, re-download Scryfall's bulk JSON and replace `all_cards.json`.
