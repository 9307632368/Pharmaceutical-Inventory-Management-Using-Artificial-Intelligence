#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# stockout_training_v1_1_3.py  ––  compatible with scikit‑learn 1.1.x
import pandas as pd, numpy as np, joblib
from pathlib import Path


# ─── Paths (adjust to your preference) ───────────────────────────────────────
CSV_PATH   = Path(r"F:/pol/Pharmaceutical Inventory Management Using Artificial Intelligence/Dataset/stockout_dataset.csv")
MODEL_PATH = Path(r"F:/pol/Pharmaceutical Inventory Management Using Artificial Intelligence/testing src 4/stockout_predictor.pkl")
ENC_PATH   = Path(r"F:/pol/Pharmaceutical Inventory Management Using Artificial Intelligence/testing src 4/label_encoders.pkl")



"""
retrain_stockout.py
──────────────────────────────────────────────────
* Re‑creates stock‑out Random‑Forest model
* Saves model & label encoders that match THIS Python / sklearn version
* Generates confusion‑matrix & feature‑importance PNGs
"""

import pandas as pd, numpy as np, joblib
from pathlib import Path
import matplotlib.pyplot as plt, seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (classification_report, confusion_matrix,
                             accuracy_score, precision_score, recall_score,
                             f1_score, roc_auc_score)
import sklearn, sys

# ─── file locations ──────────────────────────────────────────────────────────
CSV_PATH   = Path(r"F:/pol/Pharmaceutical Inventory Management Using Artificial Intelligence/Dataset/stockout_dataset.csv")
MODEL_PATH = Path(r"F:/pol/Pharmaceutical Inventory Management Using Artificial Intelligence/testing src 4/stockout_predictor.pkl")
ENC_PATH   = Path(r"F:/pol/Pharmaceutical Inventory Management Using Artificial Intelligence/testing src 4/label_encoders.pkl")

print(f"🔰 Using Python {sys.version.split()[0]} | scikit‑learn {sklearn.__version__}")

# ─── load & basic cleanup ────────────────────────────────────────────────────
df = pd.read_csv(CSV_PATH)
df.fillna(method="ffill", inplace=True)

# ─── feature engineering (must match Streamlit preprocessing) ───────────────
df["Sales_Rate"]      = df["Daily_Sales"] / (df["Current_Stock"] + 1)
df["Stock_Days_Left"] = df["Current_Stock"] / (df["Daily_Sales"] + 1)
df["Outbreak_Indicator"] = df["Outbreak Indicator"].str.contains("yes", case=False, na=False).astype(int)

# ─── label‑encode categorical columns ───────────────────────────────────────
label_encoders = {}
for col in ["Medicine Name", "Category", "Region"]:
    le = LabelEncoder().fit(df[col].astype(str))
    df[col] = le.transform(df[col].astype(str))
    label_encoders[col] = le

# ─── features & target ───────────────────────────────────────────────────────
FEATURES = [
    "Medicine Name","Current_Stock","Daily_Sales","Lead_Time_Days",
    "Reorder_Level","Sales_Rate","Stock_Days_Left",
    "Category","Region","Outbreak_Indicator"
]
X = df[FEATURES]
y = df["Stockout_Alert"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, stratify=y, test_size=0.20, random_state=42)

# ─── model ──────────────────────────────────────────────────────────────────
rf = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced",
    n_jobs=-1,
)
rf.fit(X_train, y_train)

# ─── evaluation ─────────────────────────────────────────────────────────────
y_pred  = rf.predict(X_test)
y_proba = rf.predict_proba(X_test)[:, 1]

print("\n📋 Classification Report\n", classification_report(y_test, y_pred, zero_division=0))
print("Accuracy :", accuracy_score(y_test, y_pred))
print("Precision:", precision_score(y_test, y_pred))
print("Recall   :", recall_score(y_test, y_pred))
print("F1 Score :", f1_score(y_test, y_pred))
print("ROC AUC  :", roc_auc_score(y_test, y_proba))

# confusion matrix
cm = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(6,5))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues",
            xticklabels=["OK","Stock‑out"],
            yticklabels=["OK","Stock‑out"])
plt.title("Confusion Matrix")
plt.tight_layout(); plt.savefig("confusion_matrix.png"); plt.close()

# feature importance
imp   = rf.feature_importances_
order = np.argsort(imp)[::-1]
plt.figure(figsize=(9,6))
sns.barplot(x=imp[order], y=np.array(FEATURES)[order])
plt.title("Feature Importance")
plt.tight_layout(); plt.savefig("feature_importance.png"); plt.close()

# ─── save artefacts ─────────────────────────────────────────────────────────
joblib.dump(rf, MODEL_PATH)
joblib.dump(label_encoders, ENC_PATH)
print(f"\n✅ Model saved to   {MODEL_PATH}")
print(f"✅ Encoders saved to {ENC_PATH}")
