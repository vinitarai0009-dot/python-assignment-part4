import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("students.csv")

# Add avg_score column (average of the 5 core subjects)
subject_cols = ['math', 'science', 'english', 'history', 'pe']
df['avg_score'] = df[subject_cols].mean(axis=1)

# --------------------------------------------------------------
# 1. Bar Chart – Average score per subject across all students
# --------------------------------------------------------------
plt.figure(figsize=(8, 5))
subject_means = df[subject_cols].mean()
plt.bar(subject_means.index, subject_means.values, color='skyblue')
plt.title('Average Score per Subject')
plt.xlabel('Subject')
plt.ylabel('Average Score')
plt.ylim(0, 100)
plt.savefig('plot1_bar.png')
plt.show()

# --------------------------------------------------------------
# 2. Histogram – Distribution of math scores (5 bins)
# --------------------------------------------------------------
plt.figure(figsize=(8, 5))
plt.hist(df['math'], bins=5, edgecolor='black', alpha=0.7)
mean_math = df['math'].mean()
plt.axvline(mean_math, color='red', linestyle='dashed', linewidth=1,
            label=f'Mean = {mean_math:.1f}')
plt.title('Distribution of Math Scores')
plt.xlabel('Math Score')
plt.ylabel('Frequency')
plt.legend()
plt.savefig('plot2_histogram.png')
plt.show()

# --------------------------------------------------------------
# 3. Scatter Plot – study_hours_per_day vs avg_score
#    Colour by Pass/Fail
# --------------------------------------------------------------
plt.figure(figsize=(8, 5))
pass_df = df[df['passed'] == 1]
fail_df = df[df['passed'] == 0]

plt.scatter(pass_df['study_hours_per_day'], pass_df['avg_score'],
            color='green', label='Pass', alpha=0.7, s=60)
plt.scatter(fail_df['study_hours_per_day'], fail_df['avg_score'],
            color='red', label='Fail', alpha=0.7, s=60)

plt.title('Study Hours vs Average Score')
plt.xlabel('Study Hours per Day')
plt.ylabel('Average Score (Math, Science, English, History, PE)')
plt.legend()
plt.savefig('plot3_scatter.png')
plt.show()

# --------------------------------------------------------------
# 4. Box Plot – Attendance percentage for Pass vs Fail
# --------------------------------------------------------------
plt.figure(figsize=(6, 6))
pass_att = df[df['passed'] == 1]['attendance_pct'].tolist()
fail_att = df[df['passed'] == 0]['attendance_pct'].tolist()
plt.boxplot([pass_att, fail_att], tick_labels=['Pass', 'Fail'])
plt.title('Attendance Percentage by Pass/Fail Status')
plt.ylabel('Attendance (%)')
plt.savefig('plot4_boxplot.png')
plt.show()

# --------------------------------------------------------------
# 5. Line Plot – Math and Science scores for each student
# --------------------------------------------------------------
plt.figure(figsize=(10, 6))
students = df['name']
math_scores = df['math']
science_scores = df['science']

plt.plot(students, math_scores, marker='o', linestyle='-', label='Math')
plt.plot(students, science_scores, marker='s', linestyle='--', label='Science')

plt.title('Math and Science Scores by Student')
plt.xlabel('Student Name')
plt.ylabel('Score')
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()   # prevents labels from being cut off
plt.savefig('plot5_line.png')
plt.show()

print("\nAll plots saved as PNG files: plot1_bar.png, plot2_histogram.png, plot3_scatter.png, plot4_boxplot.png, plot5_line.png")