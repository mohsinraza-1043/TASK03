import pandas as pd
import numpy as np


df = pd.DataFrame({
    'FullName': ['Alice Brown', 'Bob Smith'],
    'Height': [1.65, 1.75],
    'Weight': [60, 80]
})

# Extract First Name
df['FirstName'] = df['FullName'].apply(lambda x: x.split()[0])

# Create BMI
df['BMI'] = df['Weight'] / (df['Height'] ** 2)

print(df)
