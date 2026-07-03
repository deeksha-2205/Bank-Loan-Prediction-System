import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from imblearn.over_sampling import SMOTE
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import pickle

a = pd.read_csv("loan_approval_dataset.csv")


# Remove extra spaces in column names
a.columns = a.columns.str.strip()

pd.set_option("display.max_columns", None)

print(a.head())


# ==========================================
# HANDLE MISSING VALUES
# ==========================================

print("\nMissing Values")
print(a.isnull().sum())

a.dropna(inplace=True)


# ==========================================
# LABEL ENCODING
# ==========================================

education_encoder = LabelEncoder()
self_emp_encoder = LabelEncoder()
loan_status_encoder = LabelEncoder()

a["education"] = education_encoder.fit_transform(a["education"])

a["self_employed"] = self_emp_encoder.fit_transform(a["self_employed"])

a["loan_status"] = loan_status_encoder.fit_transform(a["loan_status"])

print("\nEncoded Dataset")
print(a.head())


# ==========================================
# FEATURE & TARGET
# ==========================================

X = a.drop(["loan_status", "loan_id"], axis=1)

y = a["loan_status"]


# ==========================================
# TRAIN TEST SPLIT
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nX_train Shape :", X_train.shape)
print("X_test Shape :", X_test.shape)


# ==========================================
# BEFORE SMOTE
# ==========================================

print("\nBefore SMOTE")
print(y_train.value_counts())

plt.figure(figsize=(5,4))
sns.countplot(x=y_train)
plt.title("Before SMOTE")
plt.show()


# ==========================================
# APPLY SMOTE
# ==========================================

smote = SMOTE(random_state=42)

X_train_smote, y_train_smote = smote.fit_resample(
    X_train,
    y_train
)


# ==========================================
# AFTER SMOTE
# ==========================================

print("\nAfter SMOTE")
print(y_train_smote.value_counts())

plt.figure(figsize=(5,4))
sns.countplot(x=y_train_smote)
plt.title("After SMOTE")
plt.show()


# ==========================================
# MODEL SELECTION
# ==========================================

model = XGBClassifier(
    n_estimators=300,
    learning_rate=0.05,
    max_depth=6,
    random_state=42
)


# ==========================================
# MODEL TRAINING
# ==========================================

model.fit(X_train_smote, y_train_smote)

# ==========================================
# SAVE TRAINED MODEL
# ==========================================

pickle.dump(model, open("loan_model.pkl", "wb"))

print("Model saved successfully!")
pickle.dump(education_encoder, open("education_encoder.pkl", "wb"))

pickle.dump(self_emp_encoder, open("self_emp_encoder.pkl", "wb"))

pickle.dump(loan_status_encoder, open("loan_status_encoder.pkl", "wb"))


# ==========================================
# PREDICTION
# ==========================================

y_pred = model.predict(X_test)


# ==========================================
# MODEL EVALUATION
# ==========================================

print("\nAccuracy Score")
print(accuracy_score(y_test, y_pred))

print("\nClassification Report")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix")
print(confusion_matrix(y_test, y_pred))


# ==========================================
# CONFUSION MATRIX PLOT
# ==========================================

cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(6,5))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues"
)

plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Confusion Matrix")

plt.show()


# ==========================================
# USER DEFINED PREDICTION
# ==========================================

print("\nEnter Applicant Details")

no_of_dependents = int(input("No of Dependents: "))
education = int(input("Education (0=Graduate,1=Not Graduate): "))
self_employed = int(input("Self Employed (0=No,1=Yes): "))
income_annum = int(input("Annual Income: "))
loan_amount = int(input("Loan Amount: "))
loan_term = int(input("Loan Term: "))
cibil_score = int(input("CIBIL Score: "))
residential_assets_value = int(input("Residential Assets Value: "))
commercial_assets_value = int(input("Commercial Assets Value: "))
luxury_assets_value = int(input("Luxury Assets Value: "))
bank_asset_value = int(input("Bank Asset Value: "))

user_data = pd.DataFrame([[
    no_of_dependents,
    education,
    self_employed,
    income_annum,
    loan_amount,
    loan_term,
    cibil_score,
    residential_assets_value,
    commercial_assets_value,
    luxury_assets_value,
    bank_asset_value
]], columns=X.columns)


prediction = model.predict(user_data)

status = le.inverse_transform(prediction)

print("\nPredicted Loan Status :", status[0])