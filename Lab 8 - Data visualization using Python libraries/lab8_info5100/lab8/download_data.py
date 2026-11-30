"""
Rebuilds data/breast_cancer.csv from the UCI Breast Cancer Wisconsin
(Diagnostic) dataset.

Source: UC Irvine Machine Learning Repository
        https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic

scikit-learn ships this UCI dataset locally, so no download is required.
Run:  python download_data.py
"""

import os
import pandas as pd
from sklearn.datasets import load_breast_cancer

os.makedirs("data", exist_ok=True)

data = load_breast_cancer(as_frame=True)
df = data.frame.copy()

# Make the column names filename- and attribute-safe
df.columns = [c.replace(" ", "_") for c in df.columns]

# scikit-learn encodes 0 = malignant, 1 = benign
df["diagnosis"] = df["target"].map({0: "Malignant", 1: "Benign"})
df = df.drop(columns=["target"])

df.to_csv("data/breast_cancer.csv", index=False)
print("Wrote data/breast_cancer.csv -", df.shape[0], "rows,", df.shape[1], "columns")
print(df["diagnosis"].value_counts())
