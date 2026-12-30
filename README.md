# Web Form Data Automation

A modular Python & Playwright utility for automating structured data entry from CSV/Excel files into web forms with real-time logging.

## Features
- Reads `.csv` and `.xlsx` source files via `pandas` and `openpyxl`
- Configurable field mapping and selectors (`config/mapping.py`)
- Persistent browser session support with automatic viewport scaling
- Randomized delays between actions
- Real-time status logging to CSV and Excel (`logs/`)

## Tech Stack
- Python 3.10+
- Playwright
- Pandas
- OpenPyXL
