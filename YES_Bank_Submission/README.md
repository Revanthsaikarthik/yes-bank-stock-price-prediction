# YES Bank Stock Closing Price Prediction

## Project overview
This project studies monthly YES Bank stock prices and builds regression models to estimate the next month's closing price. It follows the supplied project brief and sample EDA/ML submission template structure.

## Dataset
- 185 monthly observations from July 2005 to November 2020
- Fields: Date, Open, High, Low, Close
- Source file: `data/data_YesBank_StockPrices.csv`
- Historical dataset only; it is not a live market feed.

## Project objectives
- Explore historical stock-price behaviour and volatility
- Inspect missing values, duplicates and outliers
- Analyze OHLC relationships and correlations
- Engineer lagged and rolling time-series features
- Compare at least two regression models against a persistence baseline
- Tune model hyperparameters using time-series cross-validation
- Evaluate MAE, RMSE, R² and MAPE
- Present practical, appropriately qualified findings

## Repository contents
- `YES_Bank_EDA_Submission.ipynb` — EDA, charts, cleaning and hypothesis tests
- `YES_Bank_ML_Submission.ipynb` — feature engineering, model training, tuning and evaluation
- `data/` — dataset
- `outputs/` — reproducible result tables and plots generated from this run
- `models/` — saved estimator when a fitted ML model is selected

## Run in Google Colab
1. Upload either notebook to Google Colab.
2. Upload `data_YesBank_StockPrices.csv` when the upload prompt appears, or upload the whole folder to the Colab session.
3. Run all cells from top to bottom.
4. The notebooks save metrics and prediction files under `outputs/`.

## Run locally
```bash
pip install pandas numpy matplotlib seaborn scipy scikit-learn joblib jupyter
jupyter notebook
```
Open the notebooks and run all cells.

## Methodology
The ML notebook uses features available at month t to predict Close at month t+1. The dataset is sorted chronologically and split 80:20 without shuffling. Models include Linear Regression, tuned Random Forest and tuned Gradient Boosting. TimeSeriesSplit is used for tuning. A persistence baseline (next month's Close = current month's Close) is included to test whether ML adds value.

## Current measured results
These results were computed from the uploaded CSV using an 80:20 chronological holdout. Re-run the notebook to reproduce:
| Model                |    MAE |   RMSE |    R2 |   MAPE_% |
|:---------------------|-------:|-------:|------:|---------:|
| Persistence Baseline | 23.357 | 38.314 | 0.911 |   21.921 |
| Random Forest        | 32.579 | 46.187 | 0.870 |   39.878 |
| Gradient Boosting    | 36.466 | 47.845 | 0.861 |   56.398 |
| Linear Regression    | 36.730 | 52.209 | 0.834 |   50.089 |

## Important limitations
The dataset ends in November 2020 and contains only monthly OHLC prices. It excludes volume, broad-market indices, corporate actions, macroeconomic variables and news. A single holdout is not proof of future predictive performance. The work is for education only and is not investment advice.
