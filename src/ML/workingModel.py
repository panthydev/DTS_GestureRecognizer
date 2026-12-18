import os
from functools import partial
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import loguniform
from sklearn.base import clone
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import SGDClassifier
from sklearn.metrics import classification_report, ConfusionMatrixDisplay
from sklearn.model_selection import (train_test_split, StratifiedKFold, cross_val_predict, cross_val_score, RandomizedSearchCV)
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from testData import load_csv_data

TRAIN_CSV = "src\\ML\\Entire_Trainingset.csv"
TEST_CSV = "src\\ML\\overfitTest2Shuffled.csv"
RUN_FINAL_TEST = True #Set to true ONCE after choosing the model
SEED = 42

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)

X_train, y_train, le = load_csv_data(TRAIN_CSV)
print("shape:", X_train.shape, "| classes:", len(le.classes_))
print("missing values:", np.isnan(X_train).sum().sum())
print(pd.Series(le.inverse_transform(y_train)).value_counts().sort_index())

#The three classifiers we compared
candidates = {
    "SGD (scaled)": make_pipeline(StandardScaler(),
    SGDClassifier(random_state=SEED)),
    "SVC (scaled)" : make_pipeline(StandardScaler(), SVC()),
    "RandomForest" : RandomForestClassifier(random_state=SEED, n_jobs=-1),
    }
rows = []
for name, model in candidates.items():
    scores = cross_val_score(model, X_train, y_train, cv=cv, scoring="accuracy")
    print(f"{name}: accuracy {scores.mean():.3f} +- {scores.std():.3f}")
    rows.append({"model" : name, "mean_accuracy": scores.mean(), "std": scores.std()})
pd.DataFrame(rows).to_csv("model_comparison.csv", sep=";", decimal=",", index=False)

search = RandomizedSearchCV(
        make_pipeline(StandardScaler(), SVC()),
    param_distributions={"svc__C": loguniform(1e-1, 1e2),
                         "svc__gamma": loguniform(1e-4, 1e-1)},
    n_iter=15, cv=cv, scoring="accuracy", random_state=SEED, n_jobs=-1)
search.fit(X_train, y_train)
best_params = search.best_params_
final_svc = search.best_estimator_
print("best SVC:", best_params, "| cv accuracy:", round(search.best_score_, 3))
pd.DataFrame([search.best_params_]).assign(cv_accuracy=search.best_score_) \
    .to_csv("best_params.csv", sep=";", decimal=",", index=False)

svc_proba = make_pipeline(
    StandardScaler(),
    SVC(C=best_params["svc__C"], gamma=best_params["svc__gamma"],
        probability=True, random_state=SEED)
)
svc_proba.fit(X_train, y_train)

y_train_pred = cross_val_predict(clone(final_svc), X_train, y_train, cv=cv)
report = classification_report(y_train, y_train_pred, target_names=le.classes_, digits=3, output_dict=True)
pd.DataFrame(report).T.to_csv("report_train.csv")

fig, ax = plt.subplots(figsize=(14, 14))
ConfusionMatrixDisplay.from_predictions(y_train, y_train_pred, display_labels=le.classes_,
                                    xticks_rotation="vertical", ax=ax)
ax.set_title("Confusion matrix")
plt.tight_layout()
plt.show()
proba = cross_val_predict(clone(svc_proba), X_train, y_train, cv=cv, method="predict_proba")

out = pd.DataFrame(proba, columns=le.classes_)
out.insert(0, "true", le.inverse_transform(y_train))
out.insert(1, "predicted", le.classes_[proba.argmax(axis=1)])
out.insert(2, "confidence", proba.max(axis=1))
out.to_csv("probabilities_train.csv", index=False)

for i in range(10):
    top3 = np.argsort(proba[i])[::-1][:3]
    top3_text = ", ".join(f"{le.classes_[j]}={proba[i, j]:.3f}" for j in top3)
    print(f"Sample {i + 1} (true {le.classes_[y_train[i]]}):{top3_text}")

if RUN_FINAL_TEST:
    X_test, y_test, le_test = load_csv_data(TEST_CSV)
    if list(le_test.classes_) != list(le.classes_):
        raise ValueError("Test set has different letters than the training set: "
                         f"{set(le_test.classes_) ^ set(le.classes_)}")
    y_test_pred = svc_proba.predict(X_test)

    #Saves probability scores to csv file
    proba_test = svc_proba.predict_proba(X_test)
    out = pd.DataFrame(proba_test, columns=le.classes_)
    out.insert(0, "true", le.inverse_transform(y_test))
    out.insert(1, "predicted", le.classes_[proba_test.argmax(axis=1)])
    out.insert(2, "confidence", proba_test.max(axis=1))
    out.to_csv("probabilities_test.csv", index=False)

    for i in range(10):
        top3 = np.argsort(proba_test[i])[::-1][:3]
        top3_text = ", ".join(f"{le.classes_[j]}={proba_test[i, j]:.3f}" for j in top3)
        print(f"Test sample {i + 1} (true {le.classes_[y_test[i]]}):{top3_text}")

    print("=== SVC on the test set ===")
    #Print report to csv file
    print(classification_report(y_test, y_test_pred, target_names=le.classes_, digits=3))
    report_test = classification_report(y_test, y_test_pred, target_names=le.classes_, digits=3, output_dict=True)
    pd.DataFrame(report_test).T.to_csv("report_test.csv", sep=";", decimal=",")
    fig, ax = plt.subplots(figsize=(14, 14))
    ConfusionMatrixDisplay.from_predictions(y_test, y_test_pred, display_labels=le.classes_,
                                    cmap="Blues", xticks_rotation="vertical", ax=ax)
    ax.set_title("Confusion matrix, test set")
    plt.tight_layout()
    plt.show()
        
    joblib.dump(svc_proba, "svc_final.pkl") #Saves final model to be used in modelRun.py
    joblib.dump(le, "label_encoder.pkl") #Saves the label encoder to be used in modelRun.py
    print("saved svc_final.pkl and label_encoder.pkl")