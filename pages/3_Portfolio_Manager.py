import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from logic.portfolio import process_price_data, simulate_efficient_frontier
from content.definitions import EXPLANATIONS

st.set_page_config(page_title="Portfolio Manager", page_icon="📈")

st.title(" Modern Portfolio Manager")

# Educational Header
st.header(EXPLANATIONS["portfolio_optimization"]["title"])
st.info(EXPLANATIONS["portfolio_optimization"]["description"])

# Check for Data
if st.session_state.get('data') is None:
    st.warning("⚠️ No data found. Please go to **Data Upload** and upload a file containing Historical Stock Prices.")
else:
    # Load Data
    data = st.session_state['data']
    sheet_names = st.session_state.get('sheet_names', [])
    
    # Sheet Selection
    if isinstance(data, dict):
        sheet = st.selectbox("Select Sheet with Price Data", sheet_names)
        df = data[sheet]
    else:
        df = data

    st.divider()
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader(" Settings")
        
        # 1. Select Date Column (to set index)
        all_cols = df.columns.tolist()
        date_col = st.selectbox("Select Date Column", all_cols)
        
        # 2. Select Asset Columns
        # Filter out the date column from potential asset choices
        asset_options = [c for c in all_cols if c != date_col]
        selected_assets = st.multiselect("Select Assets to Include", asset_options, default=asset_options[:4])
        
        # 3. Risk Free Rate
        rf_rate = st.slider("Risk-Free Rate (e.g., T-Bill)", 0.0, 10.0, 3.0, 0.1) / 100
        
        run_opt = st.button("Optimize Portfolio")

    with col2:
        if run_opt and len(selected_assets) > 1:
            # Prepare Data
            try:
                # Set date index and sort
                df_clean = df.copy()
                df_clean[date_col] = pd.to_datetime(df_clean[date_col])
                df_clean = df_clean.set_index(date_col).sort_index()
                
                # Filter for selected assets and ensure numeric
                prices_df = df_clean[selected_assets].astype(float)
                
                # --- Step 1: Correlation Analysis ---
                st.subheader(EXPLANATIONS["correlation_matrix"]["title"])
                returns, mean_ret, cov_mat = process_price_data(prices_df)
                
                # Plot Correlation Heatmap
                fig_corr = px.imshow(returns.corr(), 
                                     text_auto=True, 
                                     aspect="auto",
                                     color_continuous_scale="RdBu_r",
                                     title="Asset Correlation Matrix")
                st.plotly_chart(fig_corr, use_container_width=True)
                
                # --- Step 2: Efficient Frontier Simulation ---
                st.subheader(EXPLANATIONS["efficient_frontier"]["title"])
                with st.spinner("Simulating 5,000 Portfolio Combinations..."):
                    results_df, max_sharpe_port, optimal_weights = simulate_efficient_frontier(
                        mean_ret, cov_mat, num_portfolios=5000, risk_free_rate=rf_rate
                    )
                
                # Plot Efficient Frontier
                fig_ef = px.scatter(results_df, x="Volatility", y="Return", color="Sharpe",
                                   title="Efficient Frontier (Risk vs Return)",
                                   labels={"Volatility": "Expected Risk (Std Dev)", "Return": "Expected Annual Return"},
                                   color_continuous_scale="Viridis")
                
                # Highlight the Optimal Point
                fig_ef.add_trace(go.Scatter(
                    x=[max_sharpe_port['Volatility']], 
                    y=[max_sharpe_port['Return']],
                    mode='markers',
                    marker=dict(color='red', size=15, symbol='star'),
                    name='Optimal Portfolio'
                ))
                st.plotly_chart(fig_ef, use_container_width=True)
                
                # --- Step 3: Optimal Allocation & Inference ---
                st.divider()
                st.subheader("🏆 Optimal Allocation")
                
                c1, c2 = st.columns(2)
                
                # Pie Chart
                weights_df = pd.DataFrame.from_dict(optimal_weights, orient='index', columns=['Weight'])
                weights_df = weights_df[weights_df['Weight'] > 0.01] # Filter tiny weights
                
                fig_pie = px.pie(weights_df, values='Weight', names=weights_df.index, title="Recommended Portfolio Weights")
                c1.plotly_chart(fig_pie, use_container_width=True)
                
                # Text Inference
                top_asset = weights_df['Weight'].idxmax()
                
                c2.markdown("### Performance Metrics")
                c2.metric("Sharpe Ratio", f"{max_sharpe_port['Sharpe']:.2f}")
                c2.metric("Expected Return", f"{max_sharpe_port['Return']:.1%}")
                c2.metric("Expected Volatility", f"{max_sharpe_port['Volatility']:.1%}")
                
                st.success(EXPLANATIONS["inference_portfolio"].format(
                    max_sharpe_port['Sharpe'], 
                    top_asset, 
                    max_sharpe_port['Return'], 
                    max_sharpe_port['Volatility']
                ))

            except Exception as e:
                st.error(f"An error occurred: {e}. Ensure your data contains numeric price data.")
                
        elif run_opt and len(selected_assets) <= 1:
            st.error("Please select at least 2 assets to form a portfolio.")
        
        else:
            st.info("👈 Select your assets and click 'Optimize Portfolio' to start.")