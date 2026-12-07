# YES Bank Stock Price Prediction — Machine Learning Project

## Project objective
Forecast the **next month's YES Bank closing price** from monthly historical OHLC prices. This is an educational time-series regression project, not investment advice.

## Dataset included
`data/data_YesBank_StockPrices.csv` is included in this repository package.

- Source: https://github.com/SirajShaikh96/Yes_bank_stock_prediction
- 185 monthly records, July 2005 to November 2020
- Columns: Date, Open, High, Low, Close
- Important: this is historical data ending in November 2020, not a live/current market feed.

## Quick start — Google Colab
1. Upload `YES_Bank_Stock_Prediction.ipynb` to https://colab.research.google.com/
2. Upload the included CSV when the notebook's upload cell asks for it (or run locally with the CSV in `data/`).
3. Run all cells from top to bottom.
4. Review metrics and charts in `outputs/`.

## Run locally
```bash
pip install -r requirements.txt
python src/train.py --data data/data_YesBank_StockPrices.csv
```

## Workflow
1. Data validation and cleaning
2. Exploratory data analysis
3. Lag/rolling feature engineering
4. Chronological 80/20 train/test split
5. Persistence baseline, Linear Regression and Random Forest
6. MAE, RMSE, R² and MAPE evaluation
7. Actual-vs-predicted chart, feature importance and written findings

## Measured result from the included dataset
The reproducible notebook experiment produced 179 usable observations (143 train, 36 test). The last-month-close persistence baseline was best on this holdout:

| Model | MAE (₹) | RMSE (₹) | R² | MAPE (%) |
|---|---:|---:|---:|---:|
| Last month close (baseline) | 23.80 | 38.82 | 0.9072 | 22.46 |\n| Linear Regression | 26.59 | 39.95 | 0.9017 | 31.22 |\n| Random Forest | 30.94 | 44.55 | 0.8778 | 32.98 |\n
The machine-learning regressors did **not** beat the simple baseline in this test. This is reported honestly rather than claiming unsupported model superiority.

## Limitations
The data is monthly and ends in 2020; it excludes volume, market indices, news, corporate actions and macroeconomic variables. The test is one chronological holdout, not proof of reliable future performance. Refresh the data and use walk-forward validation before making stronger claims.

## Suggested resume bullet
Built a leakage-aware time-series regression pipeline for next-month YES Bank closing-price forecasting; performed EDA, lag/rolling feature engineering, chronological evaluation, baseline comparison and error analysis.
