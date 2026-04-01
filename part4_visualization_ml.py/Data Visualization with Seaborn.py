import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv("students.csv")

# Ensure avg_score column exists (in case not computed yet)
subject_cols = ['math', 'science', 'english', 'history', 'pe']
df['avg_score'] = df[subject_cols].mean(axis=1)

# ------------------------------------------------------------------
# Plot 1: Subplot bar charts for average math and science scores
#         split by passed (Pass=1, Fail=0)
# ------------------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# Bar plot for math
sns.barplot(data=df, x='passed', y='math', ax=ax1, errorbar=None)
ax1.set_title('Average Math Score by Pass/Fail')
ax1.set_xlabel('Passed (1 = Pass, 0 = Fail)')
ax1.set_ylabel('Math Score')

# Bar plot for science
sns.barplot(data=df, x='passed', y='science', ax=ax2, errorbar=None)
ax2.set_title('Average Science Score by Pass/Fail')
ax2.set_xlabel('Passed (1 = Pass, 0 = Fail)')
ax2.set_ylabel('Science Score')

plt.tight_layout()
plt.savefig('plot_seaborn_bars.png')
plt.show()

# ------------------------------------------------------------------
# Plot 2: Scatter plot with regression lines (attendance vs avg_score)
#         coloured by passed
# ------------------------------------------------------------------
plt.figure(figsize=(8, 6))

# Plot pass group
sns.regplot(data=df[df['passed'] == 1], x='attendance_pct', y='avg_score',
            scatter_kws={'color': 'green', 'alpha': 0.6},
            line_kws={'color': 'green', 'label': 'Pass (regression)'},
            label='Pass')

# Plot fail group
sns.regplot(data=df[df['passed'] == 0], x='attendance_pct', y='avg_score',
            scatter_kws={'color': 'red', 'alpha': 0.6},
            line_kws={'color': 'red', 'label': 'Fail (regression)'},
            label='Fail')

plt.title('Attendance vs Average Score (with regression lines)')
plt.xlabel('Attendance (%)')
plt.ylabel('Average Score')
plt.legend()
plt.savefig('plot_seaborn_scatter.png')
plt.show()

print("\nPlots saved: plot_seaborn_bars.png, plot_seaborn_scatter.png")

# ------------------------------------------------------------------
# Comparison comment (to be included in the output)
# ------------------------------------------------------------------
"""
Comparison of Seaborn vs Matplotlib:
- Seaborn made it much easier to create bar plots with automatic confidence intervals and
  to split by the 'passed' column with a single line of code.
- Adding regression lines with regplot was also straightforward and required no manual
  curve fitting.
- Matplotlib gave more fine‑grained control over figure layout and axes, but required more
  code to achieve the same visual effects (e.g., manual colouring, legends, and subplot
  positioning).
- Overall, Seaborn is ideal for quick statistical visualizations, while Matplotlib is
  better for custom layouts and low‑level tweaks.
"""