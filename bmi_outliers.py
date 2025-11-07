
import pandas as pd

# Load the dataset
df = pd.read_csv('medical_insurance.csv')

# Identify outliers in bmi
Q1 = df['bmi'].quantile(0.25)
Q3 = df['bmi'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
outliers = df[(df['bmi'] < lower_bound) | (df['bmi'] > upper_bound)]

print("Outliers found in bmi:")
print(outliers)
