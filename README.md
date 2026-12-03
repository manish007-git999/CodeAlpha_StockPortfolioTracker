# CodeAlpha Stock Portfolio Tracker

A command-line application that calculates the value of stock holdings from a manually maintained price dictionary.

## Features
- Accepts stock symbols and share quantities.
- Uses predefined example prices for AAPL, TSLA, MSFT, GOOGL and AMZN.
- Validates symbols and positive whole-number quantities.
- Calculates per-stock and total investment values.
- Optionally exports a CSV report.

> Prices are illustrative hardcoded values, not real-time quotes or investment recommendations.

## Technologies
- Python 3.10+
- `csv` and `pathlib` from the standard library
- pytest

## Installation
```bash
python -m venv .venv
```
Activate:
- Windows PowerShell: `.venv\Scripts\Activate.ps1`
- Windows CMD: `.venv\Scripts\activate.bat`
- macOS/Linux: `source .venv/bin/activate`

Install dependencies:
```bash
python -m pip install -r requirements.txt
```

## Run
```bash
python main.py
```
Enter stock symbols and quantities. Submit a blank symbol after entering at least one holding. Choose `y` to create `portfolio.csv` in the current working directory.

## Test
```bash
python -m pytest -v
```

## Project structure
```text
CodeAlpha_StockPortfolioTracker/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── tests/
    └── test_main.py
```

## Future improvements
- Load prices from a verified market-data provider.
- Add transaction dates and purchase prices.
- Support fractional shares and portfolio performance history.
