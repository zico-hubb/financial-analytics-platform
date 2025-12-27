import numpy as np
import pandas as pd
import scipy.optimize as sco

def process_price_data(df):
    """
    Takes a dataframe of prices, calculates daily returns,
    and annual covariance/mean returns.
    """
    # Calculate daily percentage change
    returns = df.pct_change().dropna()
    
    # Mean Daily Returns & Covariance Matrix
    mean_daily_returns = returns.mean()
    cov_matrix = returns.cov()
    
    return returns, mean_daily_returns, cov_matrix

def simulate_efficient_frontier(mean_returns, cov_matrix, num_portfolios=5000, risk_free_rate=0.02):
    """
    Simulates random portfolio weights to generate the Efficient Frontier.
    Returns the results dataframe and the specific max sharpe ratio portfolio details.
    """
    num_assets = len(mean_returns)
    results = np.zeros((3, num_portfolios))
    weight_array = []

    for i in range(num_portfolios):
        # Generate random weights
        weights = np.random.random(num_assets)
        weights /= np.sum(weights)  # Normalize to sum to 1
        weight_array.append(weights)

        # Portfolio Return and Volatility (Standard Deviation)
        # Annualized (assuming 252 trading days)
        p_return = np.sum(weights * mean_returns) * 252
        p_std_dev = np.sqrt(np.dot(weights.T, np.dot(cov_matrix * 252, weights)))

        # Store results
        results[0,i] = p_return
        results[1,i] = p_std_dev
        # Sharpe Ratio (Return - RiskFree) / Risk
        results[2,i] = (p_return - risk_free_rate) / p_std_dev

    # Convert to DataFrame
    df_results = pd.DataFrame(results.T, columns=['Return', 'Volatility', 'Sharpe'])
    
    # Find the Portfolio with Max Sharpe Ratio
    max_sharpe_idx = df_results['Sharpe'].idxmax()
    max_sharpe_port = df_results.iloc[max_sharpe_idx]
    optimal_weights = weight_array[max_sharpe_idx]
    
    # Map weights to asset names
    weights_dict = {asset: weight for asset, weight in zip(mean_returns.index, optimal_weights)}
    
    return df_results, max_sharpe_port, weights_dict