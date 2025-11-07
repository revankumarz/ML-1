import pandas as pd
# Path to the CSV (edit if needed)
csv_path = "medical_insurance.csv"

# Load
df = pd.read_csv(csv_path)
print("Shape:", df.shape)
df.head()