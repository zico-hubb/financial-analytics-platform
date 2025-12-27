import streamlit as st
import pandas as pd
import plotly.express as px
from logic.corporate_finance import calculate_amortization, calculate_npv_irr
from content.definitions import EXPLANATIONS

st.set_page_config(page_title="Corporate Finance", page_icon="💰")

st.title(" Corporate Finance Modules")

# Tabs to switch between modes
tab1, tab2 = st.tabs([" Loan Calculator", " Project Valuation (NPV/IRR)"])

# ==========================================
# TAB 1: LOAN AMORTIZATION (Calculator Mode)
# ==========================================
with tab1:
    st.subheader(EXPLANATIONS["loan_amortization"]["title"])
    st.info(EXPLANATIONS["loan_amortization"]["description"])
    st.latex(EXPLANATIONS["loan_amortization"]["formula"])
    
    

    col1, col2, col3 = st.columns(3)
    with col1:
        principal = st.number_input("Loan Amount ($)", min_value=1000, value=100000, step=1000)
    with col2:
        rate = st.number_input("Annual Interest Rate (%)", min_value=0.1, value=5.0, step=0.1)
    with col3:
        years = st.number_input("Loan Term (Years)", min_value=1, value=30, step=1)

    if st.button("Calculate Loan"):
        df, monthly_pmt, total_interest = calculate_amortization(principal, rate/100, years)
        
        # Display Metrics
        m1, m2, m3 = st.columns(3)
        m1.metric("Monthly Payment", f"${monthly_pmt:,.2f}")
        m2.metric("Total Interest Paid", f"${total_interest:,.2f}")
        m3.metric("Total Cost of Loan", f"${(principal + total_interest):,.2f}")
        
        # Visualization: Interest vs Principal over time
        st.subheader("Payment Schedule Visualization")
        
        # Melt dataframe for stacked bar chart
        df_melt = df.melt(id_vars=["Month"], value_vars=["Principal", "Interest"], var_name="Type", value_name="Amount")
        
        fig = px.bar(df_melt, x="Month", y="Amount", color="Type", 
                     title="Principal vs Interest Portion over Time",
                     color_discrete_map={"Principal": "#4CAF50", "Interest": "#FF5722"})
        st.plotly_chart(fig, use_container_width=True)
        
        st.subheader(" Inference")
        st.write(f"Over **{years} years**, you will pay **${total_interest:,.2f}** in interest alone. "
                 f"Notice in the chart above how the red bar (Interest) dominates the early years, while the green bar (Principal) grows later. "
                 f"Making extra payments early can significantly reduce that red area.")

# ==========================================
# TAB 2: PROJECT VALUATION (Data Mode)
# ==========================================
with tab2:
    st.subheader("Net Present Value (NPV) & IRR Analysis")
    
    
    
    # Check if data exists in Session State
    if st.session_state.get('data') is not None:
        data = st.session_state['data']
        sheet_names = st.session_state.get('sheet_names', [])
        
        st.write("Select the data column containing your Cash Flows.")
        
        # Handle Sheet Selection
        if isinstance(data, dict):
            sheet = st.selectbox("Select Sheet", sheet_names, key="npv_sheet")
            df = data[sheet]
        else:
            df = data
            
        # Column Selection
        numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns.tolist()
        cf_col = st.selectbox("Select Cash Flow Column", numeric_cols)
        
        discount_rate = st.slider("Required Discount Rate (%)", 0.0, 20.0, 10.0, 0.5) / 100
        
        if st.button("Analyze Project"):
            cash_flows = df[cf_col].tolist()
            npv, irr = calculate_npv_irr(cash_flows, discount_rate)
            
            # Display Results
            c1, c2 = st.columns(2)
            c1.metric("Net Present Value (NPV)", f"${npv:,.2f}", delta_color="normal")
            c2.metric("Internal Rate of Return (IRR)", f"{irr:.2%}")
            
            # Automated Inference
            st.subheader(" Strategic Inference")
            if npv > 0:
                st.success(EXPLANATIONS["inference_good_project"].format(npv, irr, discount_rate))
                st.markdown("Recommnedation: **ACCEPT**. The project yields returns higher than the cost of capital.")
            else:
                st.error(EXPLANATIONS["inference_bad_project"].format(npv, irr))
                st.markdown("Recommnedation: **REJECT**. The project does not cover the cost of capital.")
                
            # Visualization of Cash Flows
            fig_cf = px.bar(x=range(len(cash_flows)), y=cash_flows, 
                            labels={'x': 'Period (Year)', 'y': 'Cash Flow ($)'},
                            title="Project Cash Flow Timeline",
                            color=np.array(cash_flows) > 0,
                            color_discrete_map={True: 'green', False: 'red'})
            fig_cf.update_layout(showlegend=False)
            st.plotly_chart(fig_cf)

    else:
        st.warning("⚠️ No data found. Please go to the **Data Upload** page and upload an Excel file to use this module.")