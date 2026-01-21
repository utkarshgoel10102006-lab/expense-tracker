import pandas as pd
from xgboost import XGBClassifier
import joblib

df = pd.read_csv("training_data.csv")

X = df.drop("flood", axis=1)
y = df["flood"]

model = XGBClassifier(n_estimators=200, max_depth=5)
model.fit(X, y)

joblib.dump(model, "model.pkl")
