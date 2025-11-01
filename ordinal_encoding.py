import pandas as pd

data = pd.read_csv('bmw.csv')
print("Original Data:")
print(data.head())
s = (data.dtypes == 'object')
object_cols = list(s[s].index)

print("Categorical variables:")
print(object_cols)
for col in object_cols:
    codes, uniques = pd.factorize(data[col].astype(str))
    print(f"\nMapping for column:")
    for code, cat in enumerate(uniques):
        print(f"  {cat} -> {code}")
    data[col] = codes

print("\nTransformed Data:")
print(data.head())