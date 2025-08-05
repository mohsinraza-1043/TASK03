import pandas as pd
import numpy as np

from sklearn.preprocessing import MinMaxScaler, StandardScaler

df = pd.DataFrame({'Salary': [2000, 3000, 4000, 5000]})

# Min-Max Normalization
scaler = MinMaxScaler()
df['Salary_MinMax'] = scaler.fit_transform(df[['Salary']])

# Standardization
scaler_std = StandardScaler()
df['Salary_Standard'] = scaler_std.fit_transform(df[['Salary']])

print(df)
