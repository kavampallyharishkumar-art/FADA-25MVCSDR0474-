import pandas as pd
import numpy as np

# ---------------------------------------------------------
# 1. Create a Sample Student-Performance Dataset
# ---------------------------------------------------------
data = {
    'Student_ID': range(1, 16),
    'Study_Hours': [2, 3, 5, 7, 4, 8, 1, 6, 5, 9, 3, 4, 6, 2, 7],
    'Attendance_Pct': [65, 70, 82, 95, 78, 92, 55, 88, 80, 98, 72, 75, 85, 60, 90],
    'Score': [42, 48, 68, 85, 55, 91, 35, 78, 72, 94, 49, 60, 81, 40, 88]
}

df = pd.DataFrame(data)

# Define "Pass" as Score >= 50 (1 = Pass, 0 = Fail)
df['Passed'] = np.where(df['Score'] >= 50, 1, 0)

print("--- Student Performance Dataset ---")
display(df.head())


# ---------------------------------------------------------
# 2. Descriptive Statistics
# ---------------------------------------------------------
key_vars = ['Study_Hours', 'Attendance_Pct', 'Score']

stats_summary = pd.DataFrame({
    'Mean': df[key_vars].mean(),
    'Median': df[key_vars].median(),
    'Mode': [df[col].mode().tolist() for col in key_vars],
    'Variance': df[key_vars].var(),
    'Std_Dev': df[key_vars].std()
})

print("\n--- Descriptive Statistics ---")
display(stats_summary.round(2))


# ---------------------------------------------------------
# 3. Simple and Conditional Probabilities
# ---------------------------------------------------------
study_threshold = 5

# Simple Probability: P(Passing)
p_pass = (df['Passed'] == 1).mean()

# Simple Probability: P(Study Hours >= 5)
p_high_study = (df['Study_Hours'] >= study_threshold).mean()

# Joint Probability: P(Passing AND Study Hours >= 5)
p_pass_and_high_study = ((df['Passed'] == 1) & (df['Study_Hours'] >= study_threshold)).mean()

# Conditional Probability: P(Passing | Study Hours >= 5)
high_study_group = df[df['Study_Hours'] >= study_threshold]
p_pass_given_high_study = (high_study_group['Passed'] == 1).mean()

# Conditional Probability: P(Passing | Study Hours < 5) for comparison
low_study_group = df[df['Study_Hours'] < study_threshold]
p_pass_given_low_study = (low_study_group['Passed'] == 1).mean()

print("\n--- Probability Calculations ---")
print(f"P(Pass)                           = {p_pass:.4f} ({p_pass*100:.1f}%)")
print(f"P(Study Hours >= {study_threshold})               = {p_high_study:.4f} ({p_high_study*100:.1f}%)")
print(f"P(Pass AND Study Hours >= {study_threshold})      = {p_pass_and_high_study:.4f} ({p_pass_and_high_study*100:.1f}%)")
print(f"P(Pass | Study Hours >= {study_threshold})        = {p_pass_given_high_study:.4f} ({p_pass_given_high_study*100:.1f}%)")
print(f"P(Pass | Study Hours < {study_threshold})         = {p_pass_given_low_study:.4f} ({p_pass_given_low_study*100:.1f}%)")


# ---------------------------------------------------------
# 4. Correlation Analysis
# ---------------------------------------------------------
correlation_matrix = df[key_vars].corr()

print("\n--- Correlation Matrix (Pearson) ---")
display(correlation_matrix.round(4))
