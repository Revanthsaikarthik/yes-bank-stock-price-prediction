# Project Findings

Dataset: 185 monthly observations (Jul-2005 to Nov-2020); 179 usable after lag/rolling features.
Chronological split: 143 training rows and 36 testing rows.

| Model                       |     MAE |    RMSE |     R2 |   MAPE_% |
|:----------------------------|--------:|--------:|-------:|---------:|
| Last month close (baseline) | 23.7964 | 38.8216 | 0.9072 |  22.4614 |
| Linear Regression           | 26.5917 | 39.9539 | 0.9017 |  31.2169 |
| Random Forest               | 30.9367 | 44.5457 | 0.8778 |  32.9764 |

The last-month-close baseline performed best by MAE. Linear Regression and Random Forest did not beat it. This is an educational experiment and not a trading recommendation.
