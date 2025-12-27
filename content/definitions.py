# A central dictionary for all text content

EXPLANATIONS = {
    "upload_step": {
        "title": "Data Ingestion",
        "description": "Upload your financial data (Excel/CSV). The system will clean whitespace, handle missing values, and prepare the dataset for analysis.",
        "inference": "Once data is uploaded, you can navigate to specific modules (Corporate Finance, Portfolio) to run models."
    },
    "npv": {
        "title": "Net Present Value (NPV)",
        "description": "NPV calculates the current value of a future stream of payments. It discounts future cash flows back to the present using a discount rate.",
        "formula": r"NPV = \sum_{t=1}^{T} \frac{C_t}{(1+r)^t} - C_0"
    },
    "irr": {
        "title": "Internal Rate of Return (IRR)",
        "description": "IRR is the discount rate that makes the NPV of all cash flows equal to zero. It represents the expected compound annual rate of return.",
        "formula": r"0 = \sum_{t=1}^{T} \frac{C_t}{(1+IRR)^t} - C_0"
    },
    "loan_amortization": {
        "title": "Loan Amortization",
        "description": "Amortization is the process of paying off a debt over time through regular payments. A portion of each payment covers interest, and the remaining portion reduces the principal balance.",
        "formula": r"PMT = P \times \frac{r(1+r)^n}{(1+r)^n - 1}"
    },
    "inference_good_project": "**Positive Inference**: The NPV is positive ({:.2f}), indicating this project is expected to generate value. The IRR ({:.2%}) exceeds your required rate of return ({:.2%}).",
    "inference_bad_project": "**Cautionary Inference**: The NPV is negative ({:.2f}). This project destroys value at the current discount rate. The IRR ({:.2%}) is below your hurdle rate.",
    "portfolio_optimization": {
        "title": "Modern Portfolio Theory (Markowitz)",
        "description": "This module uses mean-variance optimization to find the best allocation of assets. It balances the trade-off between expected return and risk (volatility).",
        "formula": r"\text{Maximize } \frac{E(R_p) - R_f}{\sigma_p} \quad (\text{Sharpe Ratio})"
    },
    "efficient_frontier": {
        "title": "The Efficient Frontier",
        "description": "The curve representing the set of optimal portfolios that offer the highest expected return for a defined level of risk. Portfolios below this curve are sub-optimal."
    },
    "correlation_matrix": {
        "title": "Correlation Matrix",
        "description": "Displays how assets move in relation to each other. Values close to 1 mean they move together; values close to -1 mean they move in opposite directions. Low correlation helps diversification."
    },
    "inference_portfolio": "**Optimization Result**: To maximize your risk-adjusted return (Sharpe Ratio: {:.2f}), the model recommends a heavy allocation in **{}**. This portfolio has an expected annual return of **{:.1%}** with a volatility of **{:.1%}**.",
    "monte_carlo": {
        "title": "Monte Carlo Simulation",
        "description": "A computational algorithm that relies on repeated random sampling to obtain numerical results. In finance, it simulates thousands of possible future price paths for an asset to estimate risk and probability.",
        "formula": r"S_t = S_{t-1} \cdot e^{(\mu - \frac{\sigma^2}{2})dt + \sigma \sqrt{dt} Z}"
    },
    "var": {
        "title": "Value at Risk (VaR)",
        "description": "VaR estimates the maximum potential loss of an investment over a specified time frame with a given confidence level (e.g., 95%).",
        "inference": "At a 95% confidence level, your daily VaR is {:.2%}. This means there is a 5% chance your portfolio could fall by more than {:.2%} in a single day."
    },
    "forecasting": {
        "title": "Trend Forecasting (Linear Regression)",
        "description": "Uses statistical regression to identify the underlying trend in your historical data and projects it forward. Best for stable growth metrics like Revenue or OpEx.",
        "formula": r"y = \alpha + \beta x + \epsilon"
    },
    "cagr": {
        "title": "CAGR (Compound Annual Growth Rate)",
        "description": "The mean annual growth rate of an investment over a specified period of time longer than one year."
    }
}