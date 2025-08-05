import pandas as pd
import numpy as np

df = pd.DataFrame({
    'Review': ['Good product', 'Very bad experience', 'Average']
})

# Extract text features
df['Char_Count'] = df['Review'].apply(len)
df['Word_Count'] = df['Review'].apply(lambda x: len(x.split()))

print(df)
