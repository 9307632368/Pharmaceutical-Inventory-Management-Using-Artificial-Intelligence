#!/usr/bin/env python
# coding: utf-8

# In[19]:





import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (classification_report, confusion_matrix, accuracy_score,
                             precision_score, recall_score, f1_score, roc_auc_score)
import joblib

# Load your dataset
df = pd.read_csv("F:/pol/Pharmaceutical Inventory Management Using Artificial Intelligence/Dataset/stockout_dataset.csv")
df['Stockout_Alert'].value_counts()
# Fill missing values if any
df.fillna(method='ffill', inplace=True)

# Feature Engineering
df['Sales_Rate'] = df['Daily_Sales'] / (df['Current_Stock'] + 1)
df['Stock_Days_Left'] = df['Current_Stock'] / (df['Daily_Sales'] + 1)

# Convert Outbreak Indicator to binary
df['Outbreak_Indicator'] = df['Outbreak Indicator'].apply(lambda x: 1 if 'Yes' in x else 0)

# Encode categorical features
label_encoders = {}
for col in ['Medicine Name', 'Category', 'Region']:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    label_encoders[col] = le

# Feature and target selection
features = ['Medicine Name', 'Current_Stock', 'Daily_Sales', 'Lead_Time_Days',
            'Reorder_Level', 'Sales_Rate', 'Stock_Days_Left',
            'Category', 'Region', 'Outbreak_Indicator']
X = df[features]
y = df['Stockout_Alert']

# Train-test split (stratified because of imbalance)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, stratify=y, test_size=0.2, random_state=42
)

# Train model (handle imbalance with class_weight='balanced')
model = RandomForestClassifier(n_estimators=100, random_state=42, class_weight='balanced')
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)
y_proba = model.predict_proba(X_test)[:, 1]

# Performance Metrics
print("\nClassification Report:\n", classification_report(y_test, y_pred))
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Precision:", precision_score(y_test, y_pred))
print("Recall:", recall_score(y_test, y_pred))
print("F1 Score:", f1_score(y_test, y_pred))
print("ROC AUC Score:", roc_auc_score(y_test, y_proba))

# Confusion Matrix
cm = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(6, 5))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=['No Stockout', 'Stockout'], yticklabels=['No Stockout', 'Stockout'])
plt.title('Confusion Matrix')
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.tight_layout()
plt.savefig("confusion_matrix.png")
plt.show()

# Feature Importance
importances = model.feature_importances_
feature_names = X.columns
indices = np.argsort(importances)[::-1]

plt.figure(figsize=(10, 6))
sns.barplot(x=importances[indices], y=feature_names[indices])
plt.title("Feature Importance")
plt.xlabel("Importance")
plt.ylabel("Feature")
plt.tight_layout()
plt.savefig("feature_importance.png")
plt.show()

# Save model and encoders
joblib.dump(model, 'stockout_predictor.pkl')
joblib.dump(label_encoders, 'label_encoders.pkl')

# Optional: Save evaluation summary
with open("evaluation_summary.txt", "w") as f:
    f.write("Accuracy: {:.2f}\n".format(accuracy_score(y_test, y_pred)))
    f.write("Precision: {:.2f}\n".format(precision_score(y_test, y_pred)))
    f.write("Recall: {:.2f}\n".format(recall_score(y_test, y_pred)))
    f.write("F1 Score: {:.2f}\n".format(f1_score(y_test, y_pred)))
    f.write("ROC AUC Score: {:.2f}\n".format(roc_auc_score(y_test, y_proba)))
    f.write("\nClassification Report:\n")
    f.write(classification_report(y_test, y_pred))


# In[6]:


#import sys
#!{sys.executable} -m pip install seaborn


# In[ ]:




