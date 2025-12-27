import pandas as pd
import streamlit as st

def load_excel_data(uploaded_file):
    """
    Reads an Excel file and returns a dictionary of DataFrames (one per sheet)
    or a single DataFrame if only one sheet exists.
    """
    try:
        # Read the excel file
        xl = pd.ExcelFile(uploaded_file)
        
        # If multiple sheets, return a dictionary {sheet_name: dataframe}
        if len(xl.sheet_names) > 1:
            dfs = {}
            for sheet in xl.sheet_names:
                dfs[sheet] = xl.parse(sheet)
                # Basic cleaning: remove empty rows/cols and reset index
                dfs[sheet] = dfs[sheet].dropna(how='all').reset_index(drop=True)
            return dfs, xl.sheet_names
        
        # If single sheet, return just the dataframe
        else:
            df = xl.parse(0)
            df = df.dropna(how='all').reset_index(drop=True)
            return df, xl.sheet_names

    except Exception as e:
        return None, str(e)

def validate_columns(df, required_columns):
    """
    Checks if the uploaded dataframe has the necessary columns for specific calculations.
    Returns (True, []) if valid, or (False, [missing_cols]) if invalid.
    """
    missing = [col for col in required_columns if col not in df.columns]
    if missing:
        return False, missing
    return True, []