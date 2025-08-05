import pandas as pd
import numpy as np

df = pd.DataFrame({'Age': [18, 25, 35, 45, 60]})

# Binning
df['Age_Group'] = pd.cut(df['Age'], bins=[0, 20, 40, 60], labels=['Teen', 'Adult', 'Senior'])

print(df)
