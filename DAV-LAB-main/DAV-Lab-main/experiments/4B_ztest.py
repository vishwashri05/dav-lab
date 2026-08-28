"""
Experiment 4B: Hypothesis Testing - Z-Test on UCI Diabetes Dataset

AIM:
To perform a Z-test on the UCI Diabetes dataset to determine whether the mean Glucose
level significantly differs from a given population mean (e.g., 100).

H0 (Null Hypothesis): The mean Glucose level is equal to 100.
H1 (Alternative Hypothesis): The mean Glucose level is significantly different from 100.

Note: Update the file path to match your dataset location.
"""

# Import Libraries
import pandas as pd
import numpy as np
from statsmodels.stats.weightstats import ztest  # Corrected import

# Load Dataset
uci_diabetes = pd.read_csv("uci_diabetes (3).csv")

# Perform Z-Test for Glucose (Testing if mean Glucose differs from 100)
z_stat, p_value = ztest(uci_diabetes["Glucose"], value=100)

# Display Results
print(f"Z-Statistic: {z_stat:.4f}")
print(f"P-Value: {p_value:.4f}")

# Interpretation
alpha = 0.05  # 5% significance level
if p_value < alpha:
    print("Reject the null hypothesis: The mean Glucose level is significantly different from 100.")
else:
    print("Fail to reject the null hypothesis: No significant difference in mean Glucose level.")

# RESULT: The Z-test helps determine whether the mean Glucose level in the UCI Diabetes
# dataset is significantly different from 100. If the p-value < 0.05, the null hypothesis
# is rejected, indicating a significant difference. Otherwise, there is no significant
# difference.
