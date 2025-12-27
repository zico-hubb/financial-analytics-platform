import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

def generate_forecast(df, time_col, value_col, periods=3):
    """
    Performs a simple Linear Regression forecast.
    
    Parameters:
    - df: DataFrame containing the data
    - time_col: Name of the column representing time (Year, Month, etc.)
    - value_col: Name of the column to forecast (Revenue, Cost, etc.)
    - periods: How many periods ahead to predict
    
    Returns:
    - df_result: DataFrame containing historical + forecasted data
    - r2_score: The accuracy of the trend line (0 to 1)
    - cagr: Compound Annual Growth Rate
    """
    # 1. Prepare Data
    df_clean = df.dropna(subset=[value_col]).sort_values(by=time_col)
    
    # We need numeric X values for regression. 
    # If time_col is dates, we convert to ordinal; if numbers (Years), keep as is.
    try:
        if pd.api.types.is_datetime64_any_dtype(df_clean[time_col]):
            X = df_clean[time_col].map(pd.Timestamp.toordinal).values.reshape(-1, 1)
        else:
            X = df_clean[time_col].values.reshape(-1, 1)
    except:
        return None, 0, 0 # Fail gracefully if time column is weird

    y = df_clean[value_col].values
    
    # 2. Fit Regression Model
    model = LinearRegression()
    model.fit(X, y)
    r2_score = model.score(X, y)
    
    # 3. Predict Future
    last_time = X[-1][0]
    
    # Estimate step size (e.g., is it annual or daily?)
    if len(X) > 1:
        step = X[1][0] - X[0][0]
    else:
        step = 1
        
    future_X = np.array([last_time + (i * step) for i in range(1, periods + 1)]).reshape(-1, 1)
    future_y = model.predict(future_X)
    
    # 4. Calculate CAGR (Compound Annual Growth Rate)
    start_val = y[0]
    end_val = y[-1]
    n = len(y) - 1
    if start_val != 0 and n > 0:
        cagr = (end_val / start_val)**(1/n) - 1
    else:
        cagr = 0

    # 5. Combine Results
    # Create DataFrame for future
    future_df = pd.DataFrame(future_y, columns=[value_col])
    
    # Reconstruct Time labels for future
    if pd.api.types.is_datetime64_any_dtype(df_clean[time_col]):
        future_dates = [pd.Timestamp.fromordinal(int(x)) for x in future_X.flatten()]
        future_df[time_col] = future_dates
    else:
        future_df[time_col] = future_X.flatten()
        
    future_df['Type'] = 'Forecast'
    df_clean['Type'] = 'Historical'
    
    # Combine
    df_final = pd.concat([df_clean, future_df], ignore_index=True)
    
    return df_final, r2_score, cagr