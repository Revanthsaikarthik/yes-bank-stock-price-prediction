# Evaluation results\n\n| Model                |     MAE |    RMSE |     R2 |   MAPE_% |
|:---------------------|--------:|--------:|-------:|---------:|
| Persistence Baseline | 23.3573 | 38.3135 | 0.9106 |  21.9209 |
| Random Forest        | 32.5791 | 46.1871 | 0.8701 |  39.8779 |
| Gradient Boosting    | 36.4655 | 47.8446 | 0.8606 |  56.3982 |
| Linear Regression    | 36.7301 | 52.2088 | 0.8340 |  50.0894 |\n\nThe target is next month's Close. The split is chronological (80% train, 20% test). Compare the machine-learning models with the persistence baseline; do not claim ML superiority unless the metrics support it.\n