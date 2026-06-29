import pandas as pd
import numpy as np

df = pd.read_csv('customer_personality_analysis.csv')

print("Initial Dataset Info:")
df.info()

# ---------------------------------------------------------
# 2. Rename column headers to be clean and uniform
# (lowercase, no spaces)
# ---------------------------------------------------------
df.columns = df.columns.str.lower().str.replace(' ', '_').str.strip()

# ---------------------------------------------------------
# 3. Identify and handle missing values
# ---------------------------------------------------------
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# Example handling: Fill numeric columns with the median and categorical with 'Unknown'
for col in df.columns:
    if df[col].dtype in ['int64', 'float64']:
        df[col] = df[col].fillna(df[col].median())
    else:
        df[col] = df[col].fillna('unknown')

# Alternatively, to just drop rows with any nulls, you would use:
# df = df.dropna()

# ---------------------------------------------------------
# 4. Remove duplicate rows
# ---------------------------------------------------------
initial_rows = len(df)
df = df.drop_duplicates()
final_rows = len(df)
print(f"\nRemoved {initial_rows - final_rows} duplicate rows.")

# ---------------------------------------------------------
# 5. Standardize text values (e.g., gender, country names)
# ---------------------------------------------------------
# Identify string/object columns and standardize them to Title Case and strip whitespace
string_cols = df.select_dtypes(include=['object']).columns
for col in string_cols:
    df[col] = df[col].astype(str).str.strip().str.title()

# ---------------------------------------------------------
# 6. Convert date formats to a consistent type 
# (e.g., dd-mm-yyyy to datetime)
# ---------------------------------------------------------
# Replace 'date_column' with the actual name of your date column
if 'date_column' in df.columns:
    df['date_column'] = pd.to_datetime(df['date_column'], errors='coerce')
    # If you need to output it strictly as dd-mm-yyyy strings later:
    # df['date_column'] = df['date_column'].dt.strftime('%d-%m-%Y')

# ---------------------------------------------------------
# 7. Check and fix data types (e.g., age should be int)
# ---------------------------------------------------------
# Replace 'age' with the actual name of your column
if 'age' in df.columns:
    df['age'] = df['age'].astype(int)

print("\nFinal Dataset Info After Cleaning:")
df.info()

# ---------------------------------------------------------
# 8. Export the Cleaned Dataset
# ---------------------------------------------------------
cleaned_filename = 'cleaned_dataset.csv'
df.to_csv(cleaned_filename, index=False)
print(f"\nCleaned dataset saved successfully as '{cleaned_filename}'.")