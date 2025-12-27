import numpy as np
import pandas as pd
from scipy.stats import norm

def calculate_var(returns, confidence_level=0.95):
    """
    Calculates Historical Value at Risk (VaR) and Conditional VaR (CVaR).
    """
    if returns.empty:
        return None, None
    
    # Sort returns to find the cutoff
    sorted_returns = returns.sort_values()
    
    # Calculate index for the confidence level
    # e.g., for 95% confidence, we look at the bottom 5% of returns
    index = int((1 - confidence_level) * len(sorted_returns))
    
    var_value = abs(sorted_returns.iloc[index])
    cvar_value = abs(sorted_returns.iloc[:index].mean())
    
    return var_value, cvar_value

def monte_carlo_simulation(start_price, mu, sigma, days, simulations):
    """
    Simulates future stock prices using Geometric Brownian Motion.
    S_t = S_0 * exp((mu - 0.5*sigma^2)*t + sigma*W_t)
    
    Parameters:
    - mu: expected annual return
    - sigma: expected annual volatility
    - days: number of days to simulate
    - simulations: number of different paths to generate
    """
    dt = 1 / 252  # Time step (1 trading day)
    
    # Create a matrix of random shocks (Z scores)
    # Shape: (days, simulations)
    Z = np.random.normal(0, 1, (days, simulations))
    
    # Calculate the drift and diffusion components
    drift = (mu - 0.5 * sigma**2) * dt
    diffusion = sigma * np.sqrt(dt) * Z
    
    # Calculate daily returns in log space
    daily_returns = np.exp(drift + diffusion)
    
    # Initialize price matrix
    price_paths = np.zeros((days + 1, simulations))
    price_paths[0] = start_price
    
    # Generate price paths
    for t in range(1, days + 1):
        price_paths[t] = price_paths[t-1] * daily_returns[t-1]
        
    return price_paths