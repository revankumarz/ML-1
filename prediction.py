# gui_predictor.py
import tkinter as tk
from tkinter import ttk, messagebox
import joblib
import pandas as pd

# Load the saved pipeline
# Make sure insurance_model.pkl is in the same folder
model = joblib.load("insurance_model.pkl")

# Allowed values (helps avoid typos)
SEX_OPTIONS = ["male", "female"]
SMOKER_OPTIONS = ["yes", "no"]
REGION_OPTIONS = ["southeast", "southwest", "northeast", "northwest"]

def predict():
    try:
        age = int(age_var.get())
        bmi = float(bmi_var.get())
        children = int(children_var.get())
        sex = sex_var.get().strip().lower()
        smoker = smoker_var.get().strip().lower()
        region = region_var.get().strip().lower()

        # Basic validation
        if sex not in SEX_OPTIONS:
            raise ValueError("Select a valid sex.")
        if smoker not in SMOKER_OPTIONS:
            raise ValueError("Select a valid smoker value.")
        if region not in REGION_OPTIONS:
            raise ValueError("Select a valid region.")
        if age <= 0 or age > 120:
            raise ValueError("Enter a sensible age (1–120).")
        if bmi <= 0 or bmi > 80:
            raise ValueError("Enter a sensible BMI (e.g., 10–80).")
        if children < 0 or children > 10:
            raise ValueError("Children should be between 0 and 10.")

        # Build a one-row DataFrame; column names must match training data
        row = pd.DataFrame([{
            "age": age,
            "sex": sex,
            "bmi": bmi,
            "children": children,
            "smoker": smoker,
            "region": region
        }])

        # Predict
        pred = model.predict(row)[0]
        result_var.set(f"Estimated Insurance Charges: {pred:,.2f}")

    except ValueError as ve:
        messagebox.showerror("Invalid input", str(ve))
    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong:\n{e}")

# --- UI ---
root = tk.Tk()
root.title("Medical Insurance Cost Predictor")
root.geometry("420x420")
root.resizable(False, False)

main = ttk.Frame(root, padding=16)
main.pack(fill="both", expand=True)

# Variables
age_var = tk.StringVar()
sex_var = tk.StringVar(value=SEX_OPTIONS[0])
bmi_var = tk.StringVar()
children_var = tk.StringVar(value="0")
smoker_var = tk.StringVar(value=SMOKER_OPTIONS[1])
region_var = tk.StringVar(value=REGION_OPTIONS[0])
result_var = tk.StringVar(value="Estimated Insurance Charges: —")

# Widgets
ttk.Label(main, text="Age").grid(row=0, column=0, sticky="w", pady=6)
ttk.Entry(main, textvariable=age_var).grid(row=0, column=1, sticky="ew")

ttk.Label(main, text="Sex").grid(row=1, column=0, sticky="w", pady=6)
ttk.Combobox(main, textvariable=sex_var, values=SEX_OPTIONS, state="readonly").grid(row=1, column=1, sticky="ew")

ttk.Label(main, text="BMI").grid(row=2, column=0, sticky="w", pady=6)
ttk.Entry(main, textvariable=bmi_var).grid(row=2, column=1, sticky="ew")

ttk.Label(main, text="Children").grid(row=3, column=0, sticky="w", pady=6)
ttk.Entry(main, textvariable=children_var).grid(row=3, column=1, sticky="ew")

ttk.Label(main, text="Smoker").grid(row=4, column=0, sticky="w", pady=6)
ttk.Combobox(main, textvariable=smoker_var, values=SMOKER_OPTIONS, state="readonly").grid(row=4, column=1, sticky="ew")

ttk.Label(main, text="Region").grid(row=5, column=0, sticky="w", pady=6)
ttk.Combobox(main, textvariable=region_var, values=REGION_OPTIONS, state="readonly").grid(row=5, column=1, sticky="ew")

ttk.Button(main, text="Predict", command=predict).grid(row=6, column=0, columnspan=2, pady=14, sticky="ew")

sep = ttk.Separator(main)
sep.grid(row=7, column=0, columnspan=2, sticky="ew", pady=8)

ttk.Label(main, textvariable=result_var, font=("Segoe UI", 11, "bold")).grid(row=8, column=0, columnspan=2, pady=6)

# layout stretch
main.columnconfigure(1, weight=1)

root.mainloop()
