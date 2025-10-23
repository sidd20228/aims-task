import pandas as pd
from sklearn.preprocessing import OrdinalEncoder

data = pd.read_csv('bmw.csv')
print("Original Data:")
print(data.head())

s = (data.dtypes == 'object')
object_cols = list(s[s].index)

print("Categorical variables:")
print(object_cols)

ordinal_encoder = OrdinalEncoder()
data[object_cols] = ordinal_encoder.fit_transform(data[object_cols])
print("\nTransformed Data:")
print(data.head())


