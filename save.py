# train_and_save_model.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error
import joblib

# 1) Load data
df = pd.read_csv("medical_insurance.csv")

# 2) Split features/target
X = df.drop("charges", axis=1)
y = df["charges"]

categorical = ["sex", "smoker", "region"]
numeric = ["age", "bmi", "children"]

# 3) Preprocess + model
preprocess = ColumnTransformer(
    transformers=[("cat", OneHotEncoder(handle_unknown="ignore"), categorical)],
    remainder="passthrough"
)
model = Pipeline(steps=[
    ("preprocess", preprocess),
    ("regressor", LinearRegression())
])

# 4) Train/test split & fit
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
model.fit(X_train, y_train)

# 5) Evaluate
pred = model.predict(X_test)
mae = mean_absolute_error(y_test, pred)
print(f"Model trained. Mean Absolute Error: {mae:.2f}")

# 6) Save the trained pipeline (preprocessing + model)
joblib.dump(model, "insurance_model.pkl")
print("Saved model to insurance_model.pkl")
