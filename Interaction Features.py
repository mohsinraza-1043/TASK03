import pandas as pd
import numpy as np

df = pd.DataFrame({
    'Height': [1.5, 1.8, 1.6],
    'Weight': [60, 75, 70]
})

# Interaction: BMI
df['BMI'] = df['Weight'] / (df['Height'] ** 2)

print(df)
