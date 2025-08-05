import pandas as pd
import numpy as np

df = pd.DataFrame({
    'JoinDate': pd.to_datetime(['2022-01-15', '2023-07-10'])
})

df['Year'] = df['JoinDate'].dt.year
df['Month'] = df['JoinDate'].dt.month
df['Day'] = df['JoinDate'].dt.day
df['Weekday'] = df['JoinDate'].dt.day_name()

print(df)
