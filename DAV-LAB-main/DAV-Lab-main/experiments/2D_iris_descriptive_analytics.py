"""
Experiment 2D: Exploring Descriptive Analytics Using the Iris Dataset

AIM:
To explore descriptive analytics using the Iris dataset with Python's Pandas and Seaborn
libraries.

Note: Update the input CSV path ('iris_dataset(2d).csv') to match your dataset location.
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('iris_dataset(2d).csv')

# Display basic information and summary statistics
print("Basic Information:")
print(df.info())
print("\nSummary Statistics:")
print(df.describe())

# Perform univariate analysis - species count
print("\nSpecies Count:")
print(df['species'].value_counts())

# Visualize data distributions using histograms
df.hist(figsize=(8, 6), edgecolor='black')
plt.suptitle('Feature Distributions')
plt.show()

# Boxplot for Sepal Length
sns.boxplot(data=df, x='species', y='sepal length (cm)')
plt.title('Sepal Length Comparison')
plt.show()

# Pairplot to analyze feature relationships
sns.pairplot(df, hue='species')
plt.show()

# RESULT: The experiment successfully demonstrated descriptive analytics on the Iris
# dataset using Pandas and Seaborn, providing insights into feature distributions and
# species differentiation.
