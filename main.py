import pandas as pd
from sklearn.preprocessing import LabelEncoder

# Read dataset
a = pd.read_csv("archive (6)/StudentPerformanceFactors.csv")

# Fill missing values
for col in a.columns:
    if a[col].dtype == "object":
       a = a.dropna(subset=["Teacher_Quality"])
# Create LabelEncoder
le = LabelEncoder()

# Encode all categorical columns except Teacher_Quality
categorical_columns = [
    "Parental_Involvement",
    "Access_to_Resources",
    "Extracurricular_Activities",
    "Motivation_Level",
    "Internet_Access",
    "Family_Income",
    "School_Type",
    "Peer_Influence",
    "Learning_Disabilities",
    "Parental_Education_Level",
    "Distance_from_Home",
    "Gender"
]

for col in categorical_columns:
    a[col] = le.fit_transform(a[col])
pd.set_option('display.max_columns', None)
# Check result
print(a)
# ==========================================
# IMPORT LIBRARIES
# ==========================================

from sklearn.model_selection import train_test_split
from imblearn.over_sampling import SMOTE
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns


# ==========================================
# ENCODE TARGET COLUMN
# ==========================================

a["Teacher_Quality"] = le.fit_transform(a["Teacher_Quality"])


# ==========================================
# FEATURE & TARGET
# ==========================================

X = a[[
    "Exam_Score",
    "Attendance",
    "Family_Income",
    "Access_to_Resources",
    "Extracurricular_Activities",
    "Previous_Scores",
    "Hours_Studied",
    "Peer_Influence"
]]
y = a["Teacher_Quality"]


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
print("X_test Shape  :", X_test.shape)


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
    n_estimators=100,
    learning_rate=0.1,
    max_depth=4,
    random_state=42,
    objective="multi:softmax",
    num_class=3
)

# ==========================================
# MODEL TRAINING
# ==========================================

model.fit(X_train_smote, y_train_smote)


importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print(importance)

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

print("\nEnter Student Details")

exam = int(input("Exam Score: "))
attendance = int(input("Attendance: "))
income = int(input("Family Income (0=Low,1=Medium,2=High): "))
resources = int(input("Access to Resources (0=Low,1=Medium,2=High): "))
extra = int(input("Extracurricular Activities (0=No,1=Yes): "))
previous = int(input("Previous Scores: "))
hours = int(input("Hours Studied: "))
peer = int(input("Peer Influence (0=Negative,1=Neutral,2=Positive): "))

user_data = pd.DataFrame([[
    exam,
    attendance,
    income,
    resources,
    extra,
    previous,
    hours,
    peer
]], columns=X.columns)


prediction = model.predict(user_data)

prediction = model.predict(user_data)

quality = le.inverse_transform(prediction)

print("\nPredicted Teacher Quality :", quality[0])