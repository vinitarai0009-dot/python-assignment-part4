import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
import numpy as np

# ------------------------------------------------------------------
# Load data
# ------------------------------------------------------------------
df = pd.read_csv("students.csv")
print("Dataset loaded. Shape:", df.shape)

# ------------------------------------------------------------------
# Step 1 – Prepare Data
# ------------------------------------------------------------------
# Features: all except 'name' and 'passed'
X = df[['math', 'science', 'english', 'history', 'pe', 'attendance_pct', 'study_hours_per_day']]
y = df['passed']

# Train/test split (80/20)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Standard scaling (fit on training data only)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print(f"\nTraining set size: {X_train.shape[0]} samples")
print(f"Test set size: {X_test.shape[0]} samples")

# ------------------------------------------------------------------
# Step 2 – Train a Logistic Regression model
# ------------------------------------------------------------------
model = LogisticRegression(random_state=42)
model.fit(X_train_scaled, y_train)

train_acc = model.score(X_train_scaled, y_train)
print(f"\nTraining accuracy: {train_acc:.2f}")

# ------------------------------------------------------------------
# Step 3 – Evaluate on test set
# ------------------------------------------------------------------
test_acc = model.score(X_test_scaled, y_test)
print(f"Test accuracy: {test_acc:.2f}\n")

# Get predictions
y_pred = model.predict(X_test_scaled)

# Retrieve student names for test indices
test_names = df.loc[X_test.index, 'name'].values

print("Test set predictions:")
print("Name".ljust(10), "Actual", "Predicted", "Result")
print("-" * 40)
for name, true, pred in zip(test_names, y_test, y_pred):
    correct = "✅" if true == pred else "❌"
    print(f"{name.ljust(10)} {true}         {pred}        {correct}")

# ------------------------------------------------------------------
# Step 4 – Feature Importance (coefficients)
# ------------------------------------------------------------------
coeff = model.coef_[0]  # array of 7 coefficients
features = X.columns.tolist()

# Pair and sort by absolute value
importance = list(zip(features, coeff))
importance_sorted = sorted(importance, key=lambda x: abs(x[1]), reverse=True)

print("\nFeature importance (coefficients) – sorted by absolute value:")
for feat, coef in importance_sorted:
    print(f"{feat:20s} {coef:+.4f}")

# Create a horizontal bar chart with colour coding (positive = green, negative = red)
plt.figure(figsize=(8, 5))
colors = ['green' if c > 0 else 'red' for c in coeff]
plt.barh(features, coeff, color=colors)
plt.axvline(0, color='black', linewidth=0.8)
plt.title('Logistic Regression Coefficients')
plt.xlabel('Coefficient Value (positive → Pass, negative → Fail)')
plt.tight_layout()
plt.savefig('feature_importance.png')
plt.show()

# ------------------------------------------------------------------
# Step 5 – Predict a new student (Bonus)
# ------------------------------------------------------------------
# Create a new student with custom values (order must match features)
new_student = [[75, 70, 68, 65, 80, 82, 3.2]]
# Scale using the same scaler
new_student_scaled = scaler.transform(new_student)

pred = model.predict(new_student_scaled)[0]
prob = model.predict_proba(new_student_scaled)[0]

print("\n--- Bonus: Prediction for a new student ---")
print(f"New student features: math=75, science=70, english=68, history=65, pe=80, attendance=82%, study_hours=3.2")
print(f"Model predicts: {'Pass' if pred == 1 else 'Fail'}")
print(f"Probability (Fail/Pass): Fail = {prob[0]:.2f}, Pass = {prob[1]:.2f}")