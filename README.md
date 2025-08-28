# INR to USD Real-Time Strength Analyzer

This Python project analyzes **INR strength/weakness vs USD** using real-time forex data from Alpha Vantage API and historical economic indicators from a CSV file.

---

## Features
- Fetches **real-time USD/INR exchange rate** from Alpha Vantage API.
- Loads and analyzes historical trade & economy data from CSV file.
- Computes **short-term vs long-term moving averages** to measure INR strength/weakness.
- Plots INR Strength percentage over time.
- Correlates INR strength with macroeconomic indicators (`InterestRate`, `TradeBalance`, `Inflation`).

---

## Requirements
Install dependencies with:
```bash
pip install -r requirements.txt
```

---

## How to Run
1. Get a free API key from [Alpha Vantage](https://www.alphavantage.co/support/#api-key).
2. Replace `YOUR_ALPHA_VANTAGE_API_KEY` in the script with your key.
3. Run the script:
```bash
python main.py
```

---

## Input Data
The CSV file `trade_and_economy.csv` should contain:
- `Timestamp` (datetime)
- `Rate` (USD/INR rate at that time)
- `InterestRate` (India interest rate %)
- `TradeBalance` (USD bn)
- `Inflation` (CPI YoY %)

---

## Output
- Console output: real-time exchange rate, correlation analysis.
- Plot: INR Strength/Weakness vs USD over time.

---

## Example CSV Row
```csv
Timestamp,Rate,InterestRate,TradeBalance,Inflation
2025-08-25 10:00:00,83.25,6.5,-15.2,4.8
```
