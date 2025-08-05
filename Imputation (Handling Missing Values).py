import pandas as pd
import numpy as np

# Sample data
df = pd.DataFrame({
    'Age': [25, 30, np.nan, 35, 40]
})

# Impute missing values with mean
df['Age_mean'] = df['Age'].fillna(df['Age'].mean())

print(df)
