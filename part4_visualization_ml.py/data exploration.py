import pandas as pd

# Load dataset (make sure students.csv is in the same folder)
df = pd.read_csv("students.csv")

print("=== Task 1: Data Exploration ===\n")

# 1. First 5 rows
print("First 5 rows:")
print(df.head())
print()

# 2. Shape and data types
print(f"Shape: {df.shape}")
print("\nData types:")
print(df.dtypes)
print()

# 3. Summary statistics
print("Summary statistics (numeric columns):")
print(df.describe())
print()

# 4. Count of pass/fail
print("Pass/Fail counts:")
print(df['passed'].value_counts())
print()

# 5. Average score per subject for passing and failing students
subject_cols = ['math', 'science', 'english', 'history', 'pe']

passing_means = df[df['passed'] == 1][subject_cols].mean()
failing_means = df[df['passed'] == 0][subject_cols].mean()

print("Average scores (Passing students):")
print(passing_means)
print("\nAverage scores (Failing students):")
print(failing_means)
print()

# 6. Student with highest overall average
df['overall_avg'] = df[subject_cols].mean(axis=1)
highest_avg_student = df.loc[df['overall_avg'].idxmax()]
print(f"Student with highest overall average: {highest_avg_student['name']} "
      f"(Average = {highest_avg_student['overall_avg']:.2f})")