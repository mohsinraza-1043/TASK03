import pandas as pd
import numpy as np

from sklearn.preprocessing import LabelEncoder

df = pd.DataFrame({'Color': ['Red', 'Blue', 'Green', 'Blue']})
le = LabelEncoder()
df['Color_encoded'] = le.fit_transform(df['Color'])

print(df)
