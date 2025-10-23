import pandas as pd
from sklearn.preprocessing import OneHotEncoder
# loading data
data = pd.read_csv('bmw.csv')
print("Original Data:")
print(data.head())
# selecting categorical columns
s = (data.dtypes == 'object')
object_cols = list(s[s].index)

print("Categorical variables:")
print(object_cols)

#for scikit-learn version < 1.4 uncomment the following line and delete the next line. (cause mera nhi chal rha tha)
#OH_encoder = OneHotEncoder(handle_unknown='ignore', sparse=False) 
OH_encoder = OneHotEncoder(handle_unknown='ignore', sparse_output=False )
OH_cols = pd.DataFrame(OH_encoder.fit_transform(data[object_cols]), columns=OH_encoder.get_feature_names_out(object_cols))
OH_cols.index = data.index
data = data.drop(object_cols, axis=1)
data = pd.concat([data, OH_cols], axis=1)
print("\nTransformed Data:")
print(data.head())