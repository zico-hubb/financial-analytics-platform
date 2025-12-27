import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from logic.derivatives import monte_carlo_simulation, calculate_var
from content.definitions import EXPLANATIONS

st.set_page_config(page_title="Risk Simulator", page_icon="🎲")

st.title(" Risk & Monte Carlo Simulator")

# Educational Content
st.header(EXPLANATIONS["monte_carlo"]["title"])
st.info(EXPLANATIONS["monte_carlo"]["description"])
st.latex(EXPLANATIONS["monte_carlo"]["formula"])

if st.session_state.get('data') is None:
    st.warning("⚠️ No data found. Please go to **Data Upload** to load historical prices.")
else:
    # Load Data
    data = st.session_state['data']
    sheet_names = st.session_state.get('sheet_names', [])
    
    if isinstance(data, dict):
        sheet = st.selectbox("Select Sheet", sheet_names)
        df = data[sheet]
    else:
        df = data

    # 1. Configuration
    st.subheader(" Simulation Settings")
    c1, c2, c3 = st.columns(3)
    
    with c1:
        # User selects the numeric column for the asset
        numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
        target_col = st.selectbox("Select Asset to Simulate", numeric_cols)
    
    with c2:
        sim_days = st.number_input("Forecast Horizon (Days)", min_value=10, value=252, step=10)
    
    with c3:
        n_sims = st.selectbox("Number of Simulations", [100, 500, 1000, 2000], index=1)

    # 2. Run Analysis
    if st.button("Run Simulation"):
        
        # Prepare historical data stats
        prices = df[target_col]
        returns = prices.pct_change().dropna()
        
        last_price = prices.iloc[-1]
        mu = returns.mean() * 252       # Annualized Return
        sigma = returns.std() * (252**0.5) # Annualized Volatility
        
        st.write(f"**Input Stats:** Last Price: ${last_price:,.2f} | Hist. Volatility: {sigma:.2%}")
        
        # --- A. Value at Risk (VaR) ---
        var_95, cvar_95 = calculate_var(returns, 0.95)
        
        st.divider()
        st.subheader(" Historical Risk Metrics")
        m1, m2 = st.columns(2)
        m1.metric("Daily Value at Risk (95%)", f"{var_95:.2%}")
        m2.metric("Conditional VaR (Expected Shortfall)", f"{cvar_95:.2%}")
        st.caption(EXPLANATIONS["var"]["inference"].format(var_95, var_95))

        # --- B. Monte Carlo Simulation ---
        with st.spinner("Generating stochastic paths..."):
            paths = monte_carlo_simulation(last_price, mu, sigma, sim_days, n_sims)
        
        st.divider()
        st.subheader(" Future Price Paths")
        
        # Plotting the paths (Limit to 100 lines for performance in plotting)
        display_limit = min(n_sims, 100)
        
        fig = go.Figure()
        
        # Add random paths
        for i in range(display_limit):
            fig.add_trace(go.Scatter(y=paths[:, i], mode='lines', opacity=0.4, line=dict(width=1), showlegend=False))
        
        # Add Average path
        mean_path = np.mean(paths, axis=1)
        fig.add_trace(go.Scatter(y=mean_path, mode='lines', line=dict(color='black', width=3), name='Average Path'))
        
        fig.update_layout(title=f"Monte Carlo Simulation ({sim_days} days ahead)", 
                          xaxis_title="Days into Future", 
                          yaxis_title="Price ($)")
        st.plotly_chart(fig, use_container_width=True)
        
        # --- C. Distribution of Final Outcomes ---
        st.subheader(" Distribution of Final Outcomes")
        
        final_prices = paths[-1, :] # The last row contains ending prices
        
        fig_hist = px.histogram(x=final_prices, nbins=50, 
                                title=f"Probability Distribution of Price in {sim_days} Days",
                                labels={'x': 'Final Price ($)'})
        
        # Add a vertical line for break-even
        fig_hist.add_vline(x=last_price, line_dash="dash", line_color="red", annotation_text="Start Price")
        st.plotly_chart(fig_hist, use_container_width=True)
        
        # Final Inference
        prob_profit = np.mean(final_prices > last_price)
        st.success(f"**Inference:** Based on {n_sims} simulations, there is a **{prob_profit:.1%}** probability that the asset price will be higher than today's price in {sim_days} days.")