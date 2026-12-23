import pandas as pd

# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_csv("a.csv", sep="\t")

print("Original Dataset:")
print(df.head())

# ==========================================
# 2. BASIC INFORMATION
# ==========================================

print("\n--- Dataset Shape ---")
print(df.shape)

print("\n--- Column Names ---")
print(df.columns.tolist())

print("\n--- Data Types ---")
print(df.dtypes)

print("\n--- Dataset Information ---")
df.info()

# ==========================================
# 3. CHECK MISSING VALUES
# ==========================================

print("\n--- Missing Values ---")
print(df.isnull().sum())

print("\n--- Missing Value Percentage ---")
print(df.isnull().mean() * 100)

# ==========================================
# 4. REMOVE DUPLICATES
# ==========================================

print("\nDuplicate Rows:", df.duplicated().sum())

df = df.drop_duplicates()

# ==========================================
# 5. CONVERT NUMERIC COLUMNS
# ==========================================

df["SeniorCitizen"] = pd.to_numeric(
    df["SeniorCitizen"], errors="coerce"
)

df["tenure"] = pd.to_numeric(
    df["tenure"], errors="coerce"
)

df["MonthlyCharges"] = pd.to_numeric(
    df["MonthlyCharges"], errors="coerce"
)

df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"], errors="coerce"
)

# ==========================================
# 6. HANDLE MISSING VALUES
# ==========================================

# Numerical columns
numeric_columns = df.select_dtypes(include=["number"]).columns

for column in numeric_columns:
    df[column] = df[column].fillna(df[column].median())

# Text columns
categorical_columns = df.select_dtypes(include=["object"]).columns

for column in categorical_columns:
    df[column] = df[column].fillna("Unknown")
    df[column] = df[column].str.strip()

# ==========================================
# 7. CHECK DATA TYPES AFTER CLEANING
# ==========================================

print("\n--- Data Types After Cleaning ---")
print(df.dtypes)

# ==========================================
# 8. CHECK MISSING VALUES AGAIN
# ==========================================

print("\n--- Missing Values After Cleaning ---")
print(df.isnull().sum())

# ==========================================
# 9. CHECK DUPLICATES AGAIN
# ==========================================

print("\n--- Duplicate Rows After Cleaning ---")
print(df.duplicated().sum())

# ==========================================
# 10. FINAL DATASET
# ==========================================

print("\n--- Cleaned Dataset ---")
print(df.head())

print("\nFinal Shape:")
print(df.shape)

# ==========================================
# 11. SAVE CLEANED DATASET
# ==========================================

df.to_csv("a_cleaned.csv", index=False)

print("\n✅ Data cleaning completed!")
print("✅ Cleaned file saved as: a_cleaned.csv")