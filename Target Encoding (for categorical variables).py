import pandas as pd
import numpy as np

df = pd.DataFrame({
    'City': ['A', 'B', 'A', 'B', 'C'],
    'Price': [100, 200, 150, 250, 300]
})

# Target mean encoding
city_avg = df.groupby('City')['Price'].mean()
df['City_encoded'] = df['City'].map(city_avg)

print(df)
