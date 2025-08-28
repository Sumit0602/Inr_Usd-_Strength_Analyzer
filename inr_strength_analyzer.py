import pandas as pd
import requests
import matplotlib.pyplot as plt
from datetime import datetime

# ----------- CONFIGURATION -----------

API_KEY = 'YOUR_ALPHA_VANTAGE_API_KEY'  # Replace with your actual API key
CSV_FILE = 'trade_and_economy.csv'      # Make sure this file is in your directory

# ----------- FETCH REAL-TIME EXCHANGE RATE -----------

def get_realtime_rate(api_key, from_cur='USD', to_cur='INR'):
    url = (
        "https://www.alphavantage.co/query?"
        "function=CURRENCY_EXCHANGE_RATE"
        f"&from_currency={from_cur}"
        f"&to_currency={to_cur}"
        f"&apikey={api_key}"
    )
    try:
        response = requests.get(url)
        data = response.json()
        rate = float(data["Realtime Currency Exchange Rate"]['5. Exchange Rate'])
        print(f"[INFO] Real-time USD to INR rate: ₹{rate}")
        return rate
    except Exception as e:
        print("[ERROR] Failed to fetch real-time rate:", e)
        return None

# ----------- LOAD AND PREPARE DATA -----------

def load_and_prepare_data(csv_file):
    try:
        df = pd.read_csv(csv_file)
        df['Timestamp'] = pd.to_datetime(df['Timestamp'])
        df.set_index('Timestamp', inplace=True)
        df = df.dropna()
        print(f"[INFO] Loaded {len(df)} rows from {csv_file}")
        return df
    except Exception as e:
        print("[ERROR] Failed to load CSV:", e)
        return pd.DataFrame()

# ----------- CALCULATE STRENGTH/WEAKNESS -----------

def compute_strength(df):
    df['MA_short'] = df['Rate'].rolling('1H').mean()
    df['MA_long'] = df['Rate'].rolling('24H').mean()
    df['Strength'] = (df['MA_short'] - df['MA_long']) / df['MA_long'] * 100
    return df

# ----------- PLOT INR STRENGTH -----------

def plot_strength(df):
    plt.figure(figsize=(12, 6))
    plt.plot(df.index, df['Strength'], label='INR Strength (%)', color='blue')
    plt.axhline(0, color='black', linestyle='--', linewidth=0.8)
    plt.title('INR Strength/Weakness vs USD Over Time')
    plt.xlabel('Time')
    plt.ylabel('Strength (%)')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# ----------- CORRELATION WITH INDICATORS -----------

def analyze_correlations(df, indicators):
    if all(ind in df.columns for ind in indicators):
        correlations = df[['Strength'] + indicators].corr()['Strength']
        print("\n[INFO] Correlation of INR Strength with Economic Indicators:")
        print(correlations)
    else:
        print("[WARNING] Some indicators not found in CSV columns.")

# ----------- MAIN FUNCTION -----------

def main():
    print("\n====== INR to USD Real-Time Strength Analyzer ======\n")
    
    # Load CSV
    df = load_and_prepare_data(CSV_FILE)
    if df.empty:
        return

    # Calculate strength based on rolling averages
    df = compute_strength(df)

    # Fetch current exchange rate
    current_rate = get_realtime_rate(API_KEY)
    if current_rate:
        print(f"[INFO] Current USD to INR Rate: ₹{current_rate:.4f}")

    # Plot INR strength
    plot_strength(df)

    # Analyze correlation with economic indicators
    economic_indicators = ['InterestRate', 'TradeBalance', 'Inflation']
    analyze_correlations(df, economic_indicators)

    print("\n[COMPLETE] Analysis Finished.\n")

# ----------- RUN SCRIPT -----------

if __name__ == "__main__":
    main()
