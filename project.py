import pandas as pd
import numpy as np

# Load the dataset
df = pd.read_csv('medical_insurance.csv')

# 1. Initial Exploration
print("--- Data Info ---")
df.info()

# 2. Summary Statistics
print("\n--- Summary Statistics ---")
print(df.describe())

# 3. Check for inconsistencies in categorical columns
print("\n--- Categorical Column Inconsistencies ---")
for col in ['sex', 'smoker', 'region']:
    print(f"Value counts for {col}:")
    print(df[col].value_counts())
    print("")

# 4. Identify outliers in numerical columns
print("\n--- Outlier Detection (using IQR method) ---")
for col in ['age', 'bmi', 'children', 'charges']:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    outliers = df[(df[col] < lower_bound) | (df[col] > upper_bound)]
    if not outliers.empty:
        print(f"Outliers found in {col}:")
        print(outliers)
    else:
        print(f"No outliers found in {col}.")
    print("")

# 5. Correlation Matrix
print("\n--- Correlation Matrix ---")
# Convert categorical variables to numeric for correlation matrix
df_corr = df.copy()
for col in ['sex', 'smoker', 'region']:
    df_corr[col] = pd.factorize(df_corr[col])[0]

print(df_corr.corr())

# This is a demonstration of updating a file.