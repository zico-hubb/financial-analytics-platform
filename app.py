import streamlit as st

# Set page config must be the very first Streamlit command
st.set_page_config(
    page_title="Financial Analytics Platform",
    page_icon="💰",
    layout="wide"
)

st.title(" Enterprise Financial Analytics Platform")

st.markdown("""
### Welcome
This platform provides a suite of financial tools for business analysis. 

**How to use:**
1. Go to **Data Upload** to load your Excel file.
2. Select a module from the sidebar (Corporate Finance, Portfolio, etc.).
3. View the educational primer, run the calculation, and read the automated inference.
""")

# Initialize session state for data if it doesn't exist
if 'data' not in st.session_state:
    st.session_state['data'] = None
if 'file_name' not in st.session_state:
    st.session_state['file_name'] = None