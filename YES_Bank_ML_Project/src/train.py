import argparse
from pathlib import Path
import numpy as np
import pandas as pd
import joblib
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--data",required=True)
    p.add_argument("--output",default="outputs")
    a=p.parse_args()
    df=pd.read_csv(a.data)
    required={"Date","Open","High","Low","Close"}
    if not required.issubset(df.columns): raise ValueError(f"Expected columns: {sorted(required)}")
    df["Date"]=pd.to_datetime(df["Date"],format="%b-%y",errors="coerce")
    if df["Date"].isna().any(): df["Date"]=pd.to_datetime(df["Date"],errors="coerce")
    for c in ["Open","High","Low","Close"]: df[c]=pd.to_numeric(df[c],errors="coerce")
    df=df.dropna(subset=["Date","Open","High","Low","Close"]).drop_duplicates().sort_values("Date")
    d=df.copy()
    d["price_range"]=d["High"]-d["Low"]
    d["open_close_change"]=d["Close"]-d["Open"]
    d["close_lag_2"]=d["Close"].shift(1)
    d["close_lag_3"]=d["Close"].shift(2)
    d["close_ma_3"]=d["Close"].rolling(3).mean()
    d["close_ma_6"]=d["Close"].rolling(6).mean()
    d["monthly_return"]=d["Close"].pct_change()
    d["target"]=d["Close"].shift(-1)
    d=d.dropna()
    features=["Open","High","Low","Close","price_range","open_close_change","close_lag_2","close_lag_3","close_ma_3","close_ma_6","monthly_return"]
    X,y=d[features],d["target"]
    cut=int(len(d)*.8); Xtr,Xte=X.iloc[:cut],X.iloc[cut:]; ytr,yte=y.iloc[:cut],y.iloc[cut:]
    models={
      "Linear Regression":make_pipeline(SimpleImputer(strategy="median"),LinearRegression()),
      "Random Forest":make_pipeline(SimpleImputer(strategy="median"),RandomForestRegressor(n_estimators=300,max_depth=4,min_samples_leaf=2,random_state=42))}
    rows=[]
    for name,m in models.items():
      m.fit(Xtr,ytr); pred=m.predict(Xte)
      rows.append({"model":name,"MAE":mean_absolute_error(yte,pred),"RMSE":np.sqrt(mean_squared_error(yte,pred)),"R2":r2_score(yte,pred)})
    metrics=pd.DataFrame(rows).sort_values("MAE")
    out=Path(a.output); out.mkdir(parents=True,exist_ok=True)
    metrics.to_csv(out/"model_metrics.csv",index=False)
    best_name=metrics.iloc[0]["model"]; joblib.dump(models[best_name],out/"best_model.joblib")
    print(metrics.to_string(index=False)); print("Best by MAE:",best_name)
if __name__=="__main__": main()
