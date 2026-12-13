import joblib
import pandas as pd
from testData import load_features

model = joblib.load("svc_final.pkl")
le = joblib.load("label_encoder.pkl")

X_new = load_features("new_data.csv")
predicted = le.inverse_transform(model.predict(X_new))

pd.DataFrame({"predicted": predicted}).to_csv("predictions.csv", sep=";", index=False)