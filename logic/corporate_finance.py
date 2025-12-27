import numpy_financial as npf
import pandas as pd
import numpy as np

def calculate_npv_irr(cash_flows, discount_rate):
    """
    Calculates NPV and IRR given a list/series of cash flows.
    Assumes time periods are 0, 1, 2... based on list index.
    """
    try:
        # npf.npv takes rate as decimal (e.g., 0.05)
        npv = npf.npv(discount_rate, cash_flows)
        
        # npf.irr returns decimal
        irr = npf.irr(cash_flows)
        
        return npv, irr
    except Exception as e:
        return None, None

def calculate_amortization(principal, annual_rate, years):
    """
    Generates a loan amortization schedule.
    Returns a DataFrame and Summary Stats.
    """
    # Monthly Rate and Payments
    period_rate = annual_rate / 12
    n_periods = years * 12
    
    # Calculate Monthly Payment (PMT)
    pmt = npf.pmt(period_rate, n_periods, -principal)
    
    schedule = []
    balance = principal
    
    for period in range(1, n_periods + 1):
        interest_payment = balance * period_rate
        principal_payment = pmt - interest_payment
        balance -= principal_payment
        
        schedule.append({
            "Month": period,
            "Payment": pmt,
            "Principal": principal_payment,
            "Interest": interest_payment,
            "Balance": max(0, balance) # Avoid negative dust
        })
        
    df_schedule = pd.DataFrame(schedule)
    
    total_interest = df_schedule['Interest'].sum()
    
    return df_schedule, pmt, total_interest