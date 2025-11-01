import pandas as pd

data = pd.read_csv('bmw.csv')

print("Original Data")
print(data.head())

num_cols = data.select_dtypes(include=['int64', 'float64'])
print(f"Numeric columns:\n{num_cols.columns.tolist()}")

print("\nMissing counts per column before imputation:")
print(num_cols.isna().sum())

data[num_cols.columns] = num_cols.fillna(num_cols.mean())

print("\nMissing counts per column after imputation:")
print(data[num_cols.columns].isna().sum())

print("\nImputed Data:")
print(data.head())
