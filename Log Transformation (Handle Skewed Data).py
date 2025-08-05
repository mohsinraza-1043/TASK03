import pandas as pd
import numpy as np

df = pd.DataFrame({'Income': [1000, 3000, 10000, 50000]})

df['Log_Income'] = np.log(df['Income'])

print(df)
