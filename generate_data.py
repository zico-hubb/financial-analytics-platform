import pandas as pd
import numpy as np
import datetime

# Setup
filename = "financial_test_data.xlsx"
writer = pd.ExcelWriter(filename, engine='openpyxl')

print("Generatng test data...")

# ==========================================
# 1. Corporate Finance Data (NPV / IRR)
# ==========================================
# Scenario: An initial investment of $1M returning cash over 10 years
years = list(range(0, 11))
cash_flows = [-1000000, 150000, 200000, 250000, 300000, 350000, 400000, 450000, 500000, 550000, 600000]

df_corp = pd.DataFrame({
    "Year": years,
    "Cash Flow": cash_flows,
    "Project Phase": ["Investment"] + ["Operations"] * 10
})
df_corp.to_excel(writer, sheet_name='Corporate_Finance', index=False)
print(" - Sheet 'Corporate_Finance' created.")

# ==========================================
# 2. Portfolio Management Data (Stocks)
# ==========================================
# Scenario: 2 years of daily prices for 4 tech stocks
dates = pd.date_range(start='2022-01-01', periods=504, freq='B') # 504 trading days
np.random.seed(42)

# Generate Random Walk prices
data_portfolio = {"Date": dates}
tickers = ['AAPL', 'MSFT', 'GOOG', 'TSLA']
start_prices = [150, 300, 2800, 900]

for ticker, start_p in zip(tickers, start_prices):
    # Daily returns normally distributed
    returns = np.random.normal(0.0005, 0.02, len(dates)) 
    price_path = start_p * (1 + returns).cumprod()
    data_portfolio[ticker] = price_path

df_port = pd.DataFrame(data_portfolio)
df_port.to_excel(writer, sheet_name='Portfolio_Data', index=False)
print(" - Sheet 'Portfolio_Data' created.")

# ==========================================
# 3. Risk Simulator Data (Monte Carlo)
# ==========================================
# Scenario: A volatile crypto asset for risk testing
dates_risk = pd.date_range(start='2023-01-01', periods=365, freq='D')
returns_risk = np.random.normal(0.001, 0.05, len(dates_risk)) # High volatility (5%)
crypto_price = 1000 * (1 + returns_risk).cumprod()

df_risk = pd.DataFrame({
    "Date": dates_risk,
    "Bitcoin_Test": crypto_price
})
df_risk.to_excel(writer, sheet_name='Risk_Simulation', index=False)
print(" - Sheet 'Risk_Simulation' created.")

# ==========================================
# 4. Forecasting Data (Revenue Trend)
# ==========================================
# Scenario: 10 Years of annual revenue history
hist_years = list(range(2014, 2024))
# Base trend + some random noise
revenue = [100 + (i * 15) + np.random.randint(-5, 5) for i in range(len(hist_years))] 
expenses = [80 + (i * 10) + np.random.randint(-2, 2) for i in range(len(hist_years))]

df_forecast = pd.DataFrame({
    "Fiscal Year": hist_years,
    "Revenue ($M)": revenue,
    "Operating Expenses ($M)": expenses
})
df_forecast.to_excel(writer, sheet_name='Forecasting_Data', index=False)
print(" - Sheet 'Forecasting_Data' created.")

# Save file
writer.close()
print(f"\n✅ Success! File '{filename}' has been generated.")