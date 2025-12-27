import streamlit as st
import plotly.express as px
from logic.forecasting import generate_forecast
from content.definitions import EXPLANATIONS

st.set_page_config(page_title="Financial Forecasting", page_icon="🔮")

st.title(" Financial Trend Forecasting")

st.header(EXPLANATIONS["forecasting"]["title"])
st.info(EXPLANATIONS["forecasting"]["description"])
st.latex(EXPLANATIONS["forecasting"]["formula"])


if st.session_state.get('data') is None:
    st.warning("⚠️ No data found. Please upload a file with Time and Value columns (e.g., Year and Revenue).")
else:
    data = st.session_state['data']
    sheet_names = st.session_state.get('sheet_names', [])
    
    if isinstance(data, dict):
        sheet = st.selectbox("Select Sheet", sheet_names)
        df = data[sheet]
    else:
        df = data
        
    st.divider()
    
    # Configuration
    c1, c2, c3 = st.columns(3)
    with c1:
        cols = df.columns.tolist()
        time_col = st.selectbox("Select Time Column (Year/Date)", cols)
    with c2:
        # Filter for numeric columns only for the value
        num_cols = df.select_dtypes(include=['number']).columns.tolist()
        val_col = st.selectbox("Select Value to Forecast", num_cols)
    with c3:
        periods = st.number_input("Periods to Forecast", min_value=1, value=3)
        
    if st.button("Generate Forecast"):
        df_res, r2, cagr = generate_forecast(df, time_col, val_col, periods)
        
        if df_res is not None:
            # Metrics
            st.subheader(" Forecast Results")
            m1, m2 = st.columns(2)
            m1.metric("Historical CAGR", f"{cagr:.2%}", help=EXPLANATIONS["cagr"]["description"])
            m2.metric("Model Confidence (R²)", f"{r2:.2f}", help="Closer to 1.0 means the trend is very strong/consistent.")
            
            # Visualization
            fig = px.line(df_res, x=time_col, y=val_col, color='Type', 
                          title=f"{val_col} Forecast",
                          symbol="Type", markers=True,
                          color_discrete_map={"Historical": "blue", "Forecast": "orange"})
            
            # Add dashed line for forecast visually
            fig.update_traces(patch={"line": {"dash": "dot"}}, selector={"legendgroup": "Forecast"}) 
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Inference
            last_hist = df_res[df_res['Type']=='Historical'][val_col].iloc[-1]
            last_fcst = df_res[df_res['Type']=='Forecast'][val_col].iloc[-1]
            growth = (last_fcst - last_hist) / last_hist
            
            st.success(f"**Inference:** If the current trend continues, {val_col} is expected to grow by **{growth:.1%}** over the next {periods} periods.")
            
            with st.expander("View Detailed Data"):
                st.dataframe(df_res)
        else:
            st.error("Could not generate forecast. Ensure your Time column is valid (Dates or Years).")