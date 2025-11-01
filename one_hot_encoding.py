import pandas as pd
# loading data
data = pd.read_csv('bmw.csv')
print("Original Data:")
print(data.head())


# Selecting categorical columns
s = (data.dtypes == 'object')
object_cols = list(s[s].index)

print("Categorical variables:")
print(object_cols)

OH_cols = pd.get_dummies(data[object_cols].astype(str), prefix=object_cols, prefix_sep='_')
OH_cols.index = data.index

data = data.drop(columns=object_cols)
data = pd.concat([data, OH_cols], axis=1)

print("\nTransformed Data:")
print(data.head())
