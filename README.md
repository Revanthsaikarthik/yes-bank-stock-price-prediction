# YES Bank Stock Price Prediction Using Machine Learning

<p align="center">
  <b>A Machine Learning Project for Historical Stock Price Analysis and Prediction</b>
</p>

## 📌 Project Overview

The YES Bank Stock Price Prediction project focuses on analyzing historical stock market data and predicting the next month's closing stock price using Machine Learning algorithms.

The project involves data preprocessing, Exploratory Data Analysis (EDA), feature engineering, model development, hyperparameter tuning, and performance evaluation.

The main objective is to understand historical stock price patterns and evaluate how effectively different regression models can predict future closing prices.

## 🎯 Project Objectives

- Analyze historical YES Bank stock price data.
- Perform data cleaning and preprocessing.
- Conduct Exploratory Data Analysis.
- Identify relationships between stock price variables.
- Perform feature engineering.
- Build multiple Machine Learning regression models.
- Tune model hyperparameters.
- Evaluate model performance using standard metrics.
- Provide practical insights and recommendations.

## 📊 Dataset Description

The dataset contains monthly historical YES Bank stock prices.

**Dataset features:**

| Feature | Description |
|---|---|
| Date | Monthly observation date |
| Open | Opening stock price |
| High | Highest stock price |
| Low | Lowest stock price |
| Close | Closing stock price |

- Total records: 185
- Data period: July 2005 – November 2020
- Data format: CSV

**Dataset Source:**  
https://github.com/SirajShaikh96/Yes_bank_stock_prediction

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook
- Google Colab

## 🤖 Machine Learning Algorithms

The project explores the following approaches:

1. Linear Regression
2. Random Forest Regressor
3. Gradient Boosting Regressor
4. Persistence Baseline for comparison

## ⚙️ Project Workflow

1. Data Collection
2. Data Understanding
3. Data Cleaning and Preprocessing
4. Exploratory Data Analysis
5. Missing Value and Outlier Analysis
6. Correlation Analysis
7. Feature Engineering
8. Train-Test Splitting
9. Model Building
10. Hyperparameter Tuning
11. Model Evaluation
12. Results Interpretation
13. Final Recommendations

## 📈 Model Evaluation Metrics

The models are evaluated using:

- **MAE:** Mean Absolute Error
- **RMSE:** Root Mean Squared Error
- **R² Score:** Coefficient of Determination
- **MAPE:** Mean Absolute Percentage Error

The persistence baseline is used to determine whether machine learning models provide an improvement over simply carrying forward the latest closing price.

## 📁 Project Structure

```text
yes-bank-stock-price-prediction/
│
├── data/
│   └── data_YesBank_StockPrices.csv
│
├── outputs/
│   ├── closing_price_trend.png
│   ├── actual_vs_predicted.png
│   ├── model_comparison_mae.png
│   ├── ohlc_correlation.png
│   ├── model_metrics.csv
│   └── test_predictions.csv
│
├── models/
│   └── best_model.joblib
│
├── YES_Bank_EDA_Submission.ipynb
├── YES_Bank_ML_Submission.ipynb
├── PROJECT_RESULTS.md
├── requirements.txt
└── README.md
```

## 🚀 How to Run the Project

### Using Google Colab

1. Download or clone this repository.
2. Open the EDA or ML notebook in Google Colab.
3. Upload the YES Bank CSV dataset when prompted.
4. Execute the notebook cells sequentially.
5. Review the generated graphs, predictions and evaluation results.

### Running Locally

Clone the repository:

```bash
git clone https://github.com/Revanthsaikarthik/yes-bank-stock-price-prediction.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Open the notebooks and execute all cells.

## 💡 Expected Outcomes

- Understanding historical YES Bank stock price movements.
- Identifying important relationships among OHLC variables.
- Comparing multiple regression algorithms.
- Understanding model prediction errors.
- Identifying the most effective approach on the selected test data.
- Developing recommendations for future improvements.

## 🔮 Future Enhancements

- Integrate updated stock market datasets.
- Include trading volume and market indicators.
- Experiment with advanced time-series forecasting models.
- Develop an interactive stock prediction dashboard.
- Implement walk-forward model validation.

## ⚠️ Limitations

- The dataset ends in November 2020.
- Only monthly historical OHLC data is available.
- External market indicators and news data are not included.
- Historical model performance does not guarantee future accuracy.

## 👨‍💻 Author

**Revanth Sai Karthik**

Machine Learning Project  
YES Bank Stock Price Prediction

## 📜 Disclaimer

This project is developed for educational and academic purposes only. It is not financial advice or an investment recommendation.
