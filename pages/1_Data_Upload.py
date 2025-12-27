import streamlit as st
import pandas as pd
from utils.file_handler import load_excel_data
from content.definitions import EXPLANATIONS

st.set_page_config(page_title="Data Upload", page_icon="📊")

# --- 1. Educational Context ---
st.header(EXPLANATIONS["upload_step"]["title"])
st.info(EXPLANATIONS["upload_step"]["description"])

# --- 2. File Uploader ---
uploaded_file = st.file_uploader("Upload Excel File (.xlsx)", type=["xlsx"])

if uploaded_file:
    # Load data using our utility function
    data, sheet_names = load_excel_data(uploaded_file)
    
    if data is not None:
        st.success("File uploaded successfully!")
        
        # Save to session state so other pages can access it
        st.session_state['data'] = data
        st.session_state['file_name'] = uploaded_file.name
        st.session_state['sheet_names'] = sheet_names

        # --- 3. Data Preview & Inference ---
        st.divider()
        st.subheader("Data Preview")
        
        # Handle multiple sheets vs single sheet
        if isinstance(data, dict):
            selected_sheet = st.selectbox("Select Sheet to Preview", sheet_names)
            df_preview = data[selected_sheet]
            st.dataframe(df_preview.head())
            rows, cols = df_preview.shape
        else:
            st.dataframe(data.head())
            rows, cols = data.shape

        # --- 4. Automated Inference (Pre-analysis) ---
        st.divider()
        st.subheader("📝 Initial Inference")
        st.write(f"**Structure:** The dataset contains **{rows} rows** and **{cols} columns**.")
        
        # Detect numeric columns to suggest analyses
        if isinstance(data, dict):
             # Just look at the first sheet for suggestion logic
             numeric_cols = data[sheet_names[0]].select_dtypes(include=['float64', 'int64']).columns
        else:
             numeric_cols = data.select_dtypes(include=['float64', 'int64']).columns

        st.markdown("Based on your data structure, here are the available modules:")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 💰 Corporate Finance")
            st.markdown("- **NPV/IRR**: Available if you have 'Year' and 'Cash Flow' columns.")
            st.markdown("- **Loan Amortization**: Calculator available (no data needed).")
            
        with col2:
            st.markdown("### 📈 Portfolio Management")
            st.markdown("- **Optimization**: Available if you have date-indexed stock returns.")
            st.markdown("- **Risk Analysis**: requires historical price data.")

    else:
        st.error(f"Error loading file: {sheet_names}") # sheet_names holds error msg here

else:
    st.warning("Please upload a file to begin.")