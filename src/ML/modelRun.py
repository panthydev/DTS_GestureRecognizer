import joblib
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import classification_report, ConfusionMatrixDisplay
from testData import load_csv_data

model = joblib.load("svc_final.pkl")
le = joblib.load("label_encoder.pkl")

X, y, le_data = load_csv_data("src\\ML\\overfitTest2Shuffled.csv")
if list(le_data.classes_) != list(le.classes_):
    raise ValueError("The letters in this file differ from the training set")
print("features:", X.shape)

y_pred = model.predict(X)

print(classification_report(y, y_pred, target_names=le.classes_, digits=3))
report = classification_report(y, y_pred, target_names=le.classes_, digits=3, output_dict=True)
pd.DataFrame(report).T.to_csv("overfitTest2New.csv", sep=";", decimal=",")

pd.DataFrame({"true": le.inverse_transform(y),
              "predicted": le.inverse_transform(y_pred)}) \
              .to_csv("predictions_newOverfit.csv", sep=";", index=False)

fig, ax = plt.subplots(figsize=(14, 14))
ConfusionMatrixDisplay.from_predictions(y, y_pred, display_labels=le.classes_,
                                    cmap="Blues", xticks_rotation="vertical", ax=ax)
ax.set_title("Confusion matrix, Overfit test")
plt.tight_layout()
plt.savefig("confusion_matrix_saved_model.png", dpi=200)
plt.show()

proba_test = model.predict_proba(X)
out = pd.DataFrame(proba_test, columns=le.classes_)
out.insert(0, "true", le.inverse_transform(y))
out.insert(1, "predicted", le.classes_[proba_test.argmax(axis=1)])
out.insert(2, "confidence", proba_test.max(axis=1))
out.to_csv("probabilities_OverfitNewTest.csv", index=False)

if "svc" in model.named_steps:
    svc = model.named_steps["svc"]
    print("Total support vectors", len(svc.support_))
    print("Support vector matrix shape", svc.support_.shape)
    per_letter = pd.DataFrame({"letter": le.classes_, "support_vectors":
    svc.n_support_})
    print(per_letter.to_string(index=False))
    per_letter.to_csv("support_vectors_per_letter.csv", sep=";", index=False)