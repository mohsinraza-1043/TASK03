import pandas as pd

# Create sample DataFrame
df = pd.DataFrame({'Color': ['Red', 'Blue', 'Green', 'Blue']})

# Apply One-Hot Encoding
df_encoded = pd.get_dummies(df, columns=['Color'])

print(df_encoded)
