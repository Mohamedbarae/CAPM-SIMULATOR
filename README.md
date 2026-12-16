# 📈 BETA-QLAB – CAPM Portfolio Optimization Simulator

## Overview

This is a Python-based financial simulation project designed to implement the Capital Asset Pricing Model (CAPM) on real-world stock market data.

IMPORTANT : This project serves as a detailed prototype for a more sophisticated  decision-support investment simulator called BETA-QLAB® .


The project analyzes, compares, and optimizes a portfolio composed of selected NYSE-listed stocks by combining modern portfolio theory, CAPM analytics, Monte Carlo simulation, and quantitative risk-adjusted performance metrics. It serves as both an educational and practical tool for portfolio construction and investment analysis. 




---

## Project Objectives
- let the user choose and customize the assets, the benchmark , and risk free rate.
- Retrieve and process real financial market data automatically.
- Analyze historical stock performance.
- Estimate systematic and total risk.
- Compute expected returns using the CAPM framework.
- Measure investment performance using Sharpe Ratios and Jensen's Alpha.
- Simulate thousands of portfolio combinations.
- Identify the optimal portfolio maximizing risk-adjusted returns.
- Generate professional financial visualizations and dashboards. 【1-8ceb6c】

---

THIS IS JUST AN INDICATIVE EXAMPLE OF THE PROJECT USAGE AND FEATURES , USERS CAN USE THIS SIMULATOR ON ANY YAHOO FINANCE LISTED ASSET AND BENCHMARK , BY EDITING THE INITIAL LISTS ( actions , marché)



## Assets Analyzed

The project analyzes four major U.S. companies representing different sectors of the economy:

| Company | Ticker | Sector |
|----------|----------|----------|
| Microsoft | MSFT | Technology |
| Walmart | WMT | Consumer & Retail |
| Bank of America | BAC | Banking & Financial Services |
| Caterpillar | CAT | Industrials |

### Benchmark Index

- S&P 500 Total Return Index (`^SP500TR`)

### Risk-Free Asset

- 3-Month U.S. Treasury Bill (`^IRX`) 【1-8ceb6c】

---

## Methodology

### 1. Data Collection

Historical market data are downloaded using the `yfinance` library.

Key characteristics:

- Monthly frequency
- Five-year observation period
- Dividend-adjusted prices
- Split-adjusted prices 【1-8ceb6c】

---

### 2. Return Computation

Monthly returns are calculated using:

```python
pct_change()
```

The resulting percentage changes are cleaned and transformed into return series suitable for further statistical analysis. 【1-8ceb6c】

---

### 3. Statistical Analysis

The simulator computes:

- Average monthly returns
- Volatility
- Covariance matrix
- Market beta coefficients

Monthly statistics are subsequently annualized according to standard financial conventions. 【1-8ceb6c】

---

### 4. CAPM Implementation

Expected returns are calculated using the CAPM formula:

```math
E(R_i) = R_f + \beta_i (R_m - R_f)
```

Where:

- \(R_f\) = Risk-free rate
- \(R_m\) = Market return
- \(\beta_i\) = Asset beta

This allows the estimation of the return required by investors for a given level of systematic risk. 【1-8ceb6c】

---

### 5. Performance Metrics

The project evaluates:

- Sharpe Ratio
- Jensen's Alpha
- CAPM Expected Return
- Historical Annual Return
- Annualized Volatility

These metrics provide a comprehensive assessment of portfolio efficiency and risk-adjusted performance. 【1-8ceb6c】

---

### 6. Portfolio Optimization

A Monte Carlo simulation generates:

```text
10,000 random portfolios
```

For each portfolio, the simulator calculates:

- Expected return
- Portfolio volatility
- Sharpe Ratio

The portfolio achieving the highest Sharpe Ratio is selected as the optimal portfolio. 【1-8ceb6c】

---

## Financial Visualizations

The project generates three major graphical outputs:

### 1. Security Market Line (SML)

The SML visualizes the relationship between expected return and systematic risk (Beta) according to CAPM.

It highlights:

- Undervalued assets (positive alpha)
- Overvalued assets (negative alpha)
- Market equilibrium positions 【1-8ceb6c】

---

### 2. Growth of a \$100 Investment

This chart illustrates the cumulative growth of a hypothetical \$100 invested in:

- Microsoft
- Walmart
- Bank of America
- Caterpillar
- S&P 500 Total Return Index
- Optimal portfolio

allowing direct performance comparison over the entire investment horizon. 【1-8ceb6c】

---

### 3. Monte Carlo Simulation & Capital Market Line

This visualization presents:

- 10,000 simulated portfolios
- Efficient frontier formation
- Capital Market Line (CML)
- Tangency portfolio with the maximum Sharpe Ratio

showing how diversification improves portfolio efficiency. 【1-8ceb6c】

---

## Sample Results

### Asset-Level Metrics

| Asset | Annual Return | Volatility | Beta | CAPM Return | Sharpe Ratio | Jensen Alpha |
|---------|---------|---------|---------|---------|---------|---------|
| Walmart (WMT) | 26.0% | 22.0% | 0.52 | 8.7% | 1.03 | +0.18 |
| Caterpillar (CAT) | 36.0% | 40.0% | 1.65 | 18.8% | 0.81 | +0.18 |
| Microsoft (MSFT) | 14.0% | 27.0% | 1.06 | 13.5% | 0.38 | +0.01 |
| Bank of America (BAC) | 9.0% | 27.0% | 1.20 | 14.8% | 0.19 | -0.05 |

【1-8ceb6c】

### Optimal Portfolio Characteristics

| Metric | Value |
|----------|----------|
| Annualized Return | 27.07% |
| Annualized Volatility | 19.18% |
| Sharpe Ratio | 1.21 |
| Portfolio Beta | 0.94 |
| Jensen's Alpha | +0.146 |

【1-8ceb6c】

### Portfolio Allocation

| Asset | Weight |
|---------|---------|
| Walmart | 57.05% |
| Caterpillar | 27.74% |
| Microsoft | 14.06% |
| Bank of America | 1.15% |

【1-8ceb6c】

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- yFinance
- Financial Mathematics
- Monte Carlo Simulation

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/beta-qlab.git
cd beta-qlab
```

Install dependencies:

```bash
pip install pandas numpy matplotlib yfinance
```

---

## Usage

Run the simulator:

```bash
python main.py
```

The program will:

1. Download market data.
2. Compute financial metrics.
3. Estimate CAPM expected returns.
4. Calculate Sharpe Ratios and Jensen's Alpha.
5. Simulate 10,000 portfolios.
6. Identify the optimal Sharpe portfolio.
7. Generate the complete graphical dashboard. 【1-8ceb6c】

---

## Project Structure

```text
BETA-QLAB/
│
├── main.py
├── requirements.txt
└── README.md.
├── LICENSE.txt
```

---

## Key Features

- Modular architecture
- Fully adaptable asset universe
- Adjustable benchmark index
- Customizable risk-free rate
- Real-time market data retrieval
- Advanced portfolio optimization
- Professional financial visualizations
- Educational implementation of CAPM and Modern Portfolio Theory 【1-8ceb6c】

---

## Author

**Mohamed Barae Sennanou**

Developed as a quantitative finance and portfolio optimization project combining:

- Capital Asset Pricing Model (CAPM)
- Modern Portfolio Theory
- Data Science
- Financial Analytics
- Monte Carlo Optimization


---

## Disclaimer

This project was developed essentially for educational and research purposes, even though it is a simulator that sources real market data and adopts a comprehensible but rigourous statiscal approach .

The results generated by the simulator should not be interpreted as financial advice, investment recommendations, or guarantees of future market performance.
