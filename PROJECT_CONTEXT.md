# Medical Insurance Cost Prediction Project

## Project Overview
This is a **machine learning project** that predicts medical insurance costs based on personal and demographic information. The project uses **Linear Regression** to estimate insurance charges based on factors like age, BMI, smoking status, and location.

---

## Dataset Description

**File:** `medical_insurance.csv`

The dataset contains medical insurance information with the following columns:

| Column | Type | Description |
|--------|------|-------------|
| `age` | Numeric | Age of the person (years) |
| `sex` | Categorical | Gender (male/female) |
| `bmi` | Numeric | Body Mass Index - measure of body fat |
| `children` | Numeric | Number of children/dependents |
| `smoker` | Categorical | Smoking status (yes/no) |
| `region` | Categorical | Geographic region (northeast, northwest, southeast, southwest) |
| `charges` | Numeric | **TARGET VARIABLE** - Medical insurance costs in dollars |

---

## Project Structure

### 1. `data.py`
**Purpose:** Basic data loading and exploration

**What it does:**
- Loads the CSV file using pandas
- Displays the shape (rows × columns)
- Shows first few rows of the dataset

**Use case:** Quick data inspection and verification

---

### 2. `project.py`
**Purpose:** Exploratory Data Analysis (EDA)

**What it does:**
- Loads the dataset
- Displays first 5 rows
- Shows dataset info (column types, non-null counts)
- Generates descriptive statistics (mean, std, min, max, quartiles)

**Use case:** Understanding data distribution and basic statistics

---

### 3. `visualization.py`
**Purpose:** Data visualization and pattern analysis

**What it does:**
- Creates 5 different visualizations:
  1. **Age vs Charges** - Scatter plot showing relationship
  2. **BMI vs Charges** - Scatter plot showing relationship
  3. **Smoker vs Charges** - Box plot comparing smoking status
  4. **Region vs Charges** - Box plot comparing regions
  5. **Correlation Heatmap** - Shows correlations between numeric features

**Use case:** Visual exploration to identify patterns and relationships

---

### 4. `train.py`
**Purpose:** Model training and evaluation (without saving)

**What it does:**
- Loads the dataset
- Splits features (X) and target variable (y)
- Defines categorical features: `sex`, `smoker`, `region`
- Defines numeric features: `age`, `bmi`, `children`
- Creates a preprocessing pipeline with **OneHotEncoder** for categorical variables
- Builds a machine learning pipeline:
  - Step 1: OneHotEncoding (converts categories to numbers)
  - Step 2: Linear Regression model
- Splits data into 80% training and 20% testing
- Trains the model
- Evaluates performance using **Mean Absolute Error (MAE)**

**Output:** Shows training success message and MAE score

---

### 5. `save.py` (train_and_save_model.py)
**Purpose:** Complete training pipeline with model persistence

**What it does:**
- All the same steps as `train.py`
- **Additionally:** Saves the trained model to `insurance_model.pkl` using `joblib`
- Uses `handle_unknown="ignore"` in OneHotEncoder for robustness

**Output:**
- Prints MAE score
- Saves model file: `insurance_model.pkl`

**Use case:** Train once, use many times (model persistence)

---

### 6. `prediction.py` (gui_predictor.py)
**Purpose:** Interactive GUI application for making predictions

**What it does:**
- Loads the saved model (`insurance_model.pkl`)
- Creates a user-friendly **Tkinter GUI** with:
  - Input fields: Age, BMI, Children
  - Dropdown menus: Sex, Smoker status, Region
  - Predict button
  - Result display showing estimated insurance charges
- Includes input validation:
  - Age: 1-120 years
  - BMI: 10-80 range
  - Children: 0-10
  - Proper categorical values
- Error handling for invalid inputs

**Use case:** End-user application for insurance cost estimation

---

### 7. `insurance_model.pkl`
**Purpose:** Serialized trained model

**What it contains:**
- Complete preprocessing pipeline (OneHotEncoder)
- Trained Linear Regression model
- Ready for deployment and predictions

---

## Technical Stack

### Libraries Used:
- **pandas** - Data manipulation and analysis
- **scikit-learn** - Machine learning (model, preprocessing, metrics)
  - `LinearRegression` - Regression algorithm
  - `OneHotEncoder` - Convert categories to binary columns
  - `ColumnTransformer` - Apply different preprocessing to different columns
  - `Pipeline` - Chain preprocessing and model together
  - `train_test_split` - Split data into train/test sets
  - `mean_absolute_error` - Evaluation metric
- **matplotlib** - Basic plotting
- **seaborn** - Statistical visualizations
- **tkinter** - GUI framework
- **joblib** - Model serialization

---

## Machine Learning Pipeline

### Preprocessing Steps:
1. **Categorical Encoding:**
   - Converts `sex`, `smoker`, `region` into numerical format
   - Uses OneHotEncoding (creates binary columns)
   - Example: `sex=male` becomes `[1, 0]` and `sex=female` becomes `[0, 1]`

2. **Numeric Features:**
   - `age`, `bmi`, `children` pass through unchanged

### Model:
- **Algorithm:** Linear Regression
- **Purpose:** Predicts continuous values (insurance charges)
- **Evaluation Metric:** Mean Absolute Error (MAE)
  - Measures average prediction error in dollars
  - Lower MAE = better model

---

## How to Use This Project

### Step 1: Explore the Data
```bash
python data.py          # Quick look at dataset
python project.py       # Detailed statistics
python visualization.py # Visual analysis
```

### Step 2: Train the Model
```bash
python train.py         # Train and evaluate (no saving)
python save.py          # Train and save model to disk
```

### Step 3: Make Predictions
```bash
python prediction.py    # Launch GUI application
```

---

## Model Performance

The model is evaluated using **Mean Absolute Error (MAE)**:
- MAE represents the average dollar amount the predictions are off by
- Example: If MAE = $2,500, predictions are typically within $2,500 of actual charges

---

## Key Insights from Data

Based on the visualization script, you can discover:
1. **Age Impact:** Older people typically have higher insurance charges
2. **BMI Impact:** Higher BMI correlates with higher charges
3. **Smoking Impact:** Smokers have significantly higher insurance costs (biggest factor)
4. **Regional Differences:** Some regions may have different cost patterns
5. **Children Impact:** Number of dependents affects insurance costs

---

## File Dependencies

```
medical_insurance.csv
    ↓
data.py, project.py, visualization.py (exploration)
    ↓
train.py (train only)
    ↓
save.py (train + save)
    ↓
insurance_model.pkl (saved model)
    ↓
prediction.py (GUI predictions)
```

---

## Future Enhancements (Suggestions)

1. Try different algorithms (Random Forest, XGBoost)
2. Add more features (medical history, occupation)
3. Perform feature engineering
4. Add cross-validation for better evaluation
5. Create a web application (Flask/Django)
6. Add model performance metrics (R², RMSE)
7. Implement hyperparameter tuning

---

## Quick Reference

**To train and save the model:**
```bash
python save.py
```

**To use the prediction GUI:**
```bash
python prediction.py
```

**To explore the data:**
```bash
python project.py
python visualization.py
```

---

## Important Notes

1. The model assumes the same feature order as training data
2. Categorical values must match exactly: lowercase, proper spelling
3. GUI includes validation to prevent common errors
4. Model file (`insurance_model.pkl`) must be in the same directory as `prediction.py`
5. All Python files assume `medical_insurance.csv` is in the same directory

---

## Success Indicators

✅ Model trained successfully when `save.py` completes without errors
✅ MAE shown after training (lower is better)
✅ GUI opens without errors
✅ Predictions return reasonable dollar amounts

---

*This project demonstrates a complete machine learning workflow: data exploration → model training → model deployment (GUI)*
