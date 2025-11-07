import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("medical_insurance.csv")

# 1. Age vs Charges
plt.figure()
sns.scatterplot(data=df, x="age", y="charges")
plt.title("Age vs Insurance Charges")
plt.xlabel("Age")
plt.ylabel("Charges")
plt.show()

# 2. BMI vs Charges
plt.figure()
sns.scatterplot(data=df, x="bmi", y="charges")
plt.title("BMI vs Insurance Charges")
plt.xlabel("BMI")
plt.ylabel("Charges")
plt.show()

# 3. Smoker vs Charges
plt.figure()
sns.boxplot(data=df, x="smoker", y="charges")
plt.title("Smoker vs Insurance Charges")
plt.xlabel("Smoker")
plt.ylabel("Charges")
plt.show()

# 4. Region vs Charges
plt.figure()
sns.boxplot(data=df, x="region", y="charges")
plt.title("Region vs Insurance Charges")
plt.xlabel("Region")
plt.ylabel("Charges")
plt.show()

# 5. Correlation Heatmap
plt.figure(figsize=(8,5))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()
