# YES Bank Stock Price Prediction Using Machine Learning

## 📌 Project Overview

This project focuses on predicting the next month's closing stock price of YES Bank using Machine Learning techniques.

Historical stock market data is analyzed, cleaned, and processed to build predictive regression models. Different models are evaluated and compared to identify their performance.

## 🎯 Objectives

- Analyze historical YES Bank stock price data.
- Perform data cleaning and preprocessing.
- Conduct Exploratory Data Analysis (EDA).
- Apply feature engineering techniques.
- Build Machine Learning regression models.
- Evaluate and compare model performance.
- Present findings and practical recommendations.

## 📂 Dataset

**Dataset:** YES Bank Historical Stock Prices

The dataset contains 185 monthly records from July 2005 to November 2020.

Features:
- Date
- Open
- High
- Low
- Close

Dataset source: https://github.com/SirajShaikh96/Yes_bank_stock_prediction

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Jupyter Notebook
- Google Colab

## 🤖 Machine Learning Models

The following approaches are implemented:

1. Linear Regression
2. Random Forest Regressor
3. Persistence Baseline for comparison

## ⚙️ Project Workflow

1. Dataset collection
2. Data cleaning and preprocessing
3. Exploratory Data Analysis
4. Feature engineering
5. Train-test splitting (80:20 chronological split)
6. Model building and training
7. Model evaluation
8. Results visualization
9. Findings and recommendations

## 📊 Model Evaluation

The models are evaluated using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score
- Mean Absolute Percentage Error (MAPE)

### Experimental Results

| Model | MAE |
|---|---:|
| Persistence Baseline | 23.80 |
| Linear Regression | 26.59 |
| Random Forest | 30.94 |

The persistence baseline performed better than the two machine learning models on the selected test dataset.

## 📈 Project Outputs

The project includes:
- Historical stock price visualization
- Actual vs Predicted price comparison
- Random Forest feature importance
- Model evaluation metrics
- Test predictions
- Final project report

## 💡 Key Findings

- Historical stock prices show considerable fluctuations.
- Feature engineering helps capture historical price patterns.
- The simple persistence baseline outperformed the tested regression models.
- Additional market indicators and updated datasets could improve future experiments.

## 🚀 How to Run the Project

### Google Colab

1. Download or clone this repository.
2. Open `YES_Bank_Stock_Prediction.ipynb` in Google Colab.
3. Upload the dataset if requested.
4. Run all notebook cells.
5. Review the generated results and visualizations.

### Run Locally

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the training script:

```bash
python src/train.py --data data/data_YesBank_StockPrices.csv
```

## 📁 Repository Structure

```text
yes-bank-stock-price-prediction/
│
├── data/
│   └── data_YesBank_StockPrices.csv
│
├── outputs/
│   ├── model_metrics.csv
│   ├── test_predictions.csv
│   ├── closing_price_trend.png
│   ├── actual_vs_predicted.png
│   └── feature_importance.png
│
├── src/
│   └── train.py
│
├── YES_Bank_Stock_Prediction.ipynb
├── YES_Bank_ML_Project_Report.pdf
├── PROJECT_FINDINGS.md
├── requirements.txt
└── README.md
```

## ⚠️ Limitations

- Dataset ends in November 2020.
- Dataset contains monthly historical data.
- Trading volume and external market indicators are not included.
- Model performance is evaluated on one chronological test split.
- Predictions should not be considered guaranteed future stock prices.

## 🔮 Future Enhancements

- Integrate updated stock market data.
- Include trading volume and market indicators.
- Experiment with XGBoost and time-series models.
- Implement walk-forward validation.
- Develop an interactive stock prediction dashboard.

## 👨‍💻 Author

**Revanth Sai Karthik**

Machine Learning Project | YES Bank Stock Price Prediction

## 📜 Disclaimer

This project is developed for educational and academic purposes only. It does not provide financial advice or investment recommendations.
