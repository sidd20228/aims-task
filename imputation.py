import pandas as pd
from sklearn.impute import SimpleImputer
# Loading dataset
data = pd.read_csv('bmw.csv')
print("Original Data:")
print(data.head())
# Selecting only numerical columns cause we can only impute numerical data with mean wala simple imputer
num_cols = data.select_dtypes(include=['int', 'float']).columns
# Imputing missing values
imputer = SimpleImputer()
data_imputed = pd.DataFrame(imputer.fit_transform(data[num_cols]), columns=num_cols)
print("\nImputed Data:")
print(data_imputed.head())