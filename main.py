# from ucimlrepo import fetch_ucirepo
# import pandas as pd

# # 1. Fetch the Heart Disease dataset from UCI (Dataset ID: 45)
# heart_disease = fetch_ucirepo(id=45)

# # 2. Extract features (clinical metrics) and target (disease diagnosis)
# X = heart_disease.data.features
# y = heart_disease.data.targets

# # 3. Combine into a single pandas DataFrame for easy inspection
# df = pd.concat([X, y], axis=1)

# # 4. Print dataset shape
# print("=== DATASET SHAPE ===")
# print(f"Total Patients (Rows): {df.shape[0]}")
# print(f"Total Columns: {df.shape[1]}")

# # 5. Print the first 5 rows
# print("\n=== FIRST 5 ROWS ===")
# print(df.to_string())

# # 6. Check for missing values (Required for Step 2)
# print("\n=== MISSING VALUES PER COLUMN ===")
# print(df.isnull().sum())

# Data Cleaning Steps (Step 2) will be performed in the next code block.
from ucimlrepo import fetch_ucirepo
import pandas as pd

# 1. Fetch the dataset
heart_disease = fetch_ucirepo(id=45)
X = heart_disease.data.features
y = heart_disease.data.targets
df = pd.concat([X, y], axis=1)

# 2. CLEANING: Drop the rows with missing values (Completes the first part of Step 2)
df_cleaned = df.dropna()

# 3. CLEANING: Convert target to Binary (0 = No Disease, 1 = Disease Present)
# The original dataset has values 0, 1, 2, 3, 4. We make anything > 0 into a 1.
df_cleaned.loc[:, 'num'] = df_cleaned['num'].apply(lambda x: 1 if x > 0 else 0)

# 4. Verify the cleaning worked
print("=== AFTER CLEANING ===")
print(f"Total Patients Remaining: {df_cleaned.shape[0]}")
print("\n=== MISSING VALUES ===")
print(df_cleaned.isnull().sum())