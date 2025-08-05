# Feature Engineering Complete Example in Python

import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, MinMaxScaler, StandardScaler, PolynomialFeatures

print("\n--- 1. Imputation (Handling Missing Values) ---")
df1 = pd.DataFrame({'Age': [25, np.nan, 30, np.nan, 35]})
df1['Age_mean'] = df1['Age'].fillna(df1['Age'].mean())
df1['Age_median'] = df1['Age'].fillna(df1['Age'].median())
df1['Age_mode'] = df1['Age'].fillna(df1['Age'].mode()[0])
print(df1)

print("\n--- 2. Encoding Categorical Variables ---")

# a. Label Encoding
df2a = pd.DataFrame({'Color': ['Red', 'Blue', 'Green', 'Blue']})
le = LabelEncoder()
df2a['Color_encoded'] = le.fit_transform(df2a['Color'])
print("\nLabel Encoding:\n", df2a)

# b. One-Hot Encoding
df2b = pd.get_dummies(df2a[['Color']], drop_first=False)
print("\nOne-Hot Encoding:\n", df2b)

print("\n--- 3. Feature Scaling ---")
df3 = pd.DataFrame({'Salary': [2000, 3000, 4000, 5000]})
scaler_minmax = MinMaxScaler()
scaler_standard = StandardScaler()
df3['Salary_MinMax'] = scaler_minmax.fit_transform(df3[['Salary']])
df3['Salary_Standard'] = scaler_standard.fit_transform(df3[['Salary']])
print(df3)

print("\n--- 4. Binning (Discretization) ---")
df4 = pd.DataFrame({'Age': [18, 25, 35, 45, 60]})
df4['Age_Group'] = pd.cut(df4['Age'], bins=[0, 20, 40, 60], labels=['Teen', 'Adult', 'Senior'])
print(df4)

print("\n--- 5. Feature Creation / Extraction ---")
df5 = pd.DataFrame({
    'FullName': ['Alice Brown', 'Bob Smith'],
    'Height': [1.65, 1.75],
    'Weight': [60, 80]
})
df5['FirstName'] = df5['FullName'].apply(lambda x: x.split()[0])
df5['BMI'] = df5['Weight'] / (df5['Height'] ** 2)
print(df5)

print("\n--- 6. Log Transformation ---")
df6 = pd.DataFrame({'Income': [1000, 3000, 10000, 50000]})
df6['Log_Income'] = np.log(df6['Income'])
print(df6)

print("\n--- 7. Interaction Features ---")
df7 = pd.DataFrame({
    'Height': [1.5, 1.8, 1.6],
    'Weight': [60, 75, 70]
})
df7['BMI'] = df7['Weight'] / (df7['Height'] ** 2)
print(df7)

print("\n--- 8. Polynomial Features ---")
df8 = pd.DataFrame({'x': [1, 2, 3]})
poly = PolynomialFeatures(degree=2, include_bias=False)
poly_features = poly.fit_transform(df8)
df8_poly = pd.DataFrame(poly_features, columns=poly.get_feature_names_out(['x']))
print(df8_poly)

print("\n--- 9. Target Encoding ---")
df9 = pd.DataFrame({
    'City': ['A', 'B', 'A', 'B', 'C'],
    'Price': [100, 200, 150, 250, 300]
})
city_avg = df9.groupby('City')['Price'].mean()
df9['City_encoded'] = df9['City'].map(city_avg)
print(df9)

print("\n--- 10. Date-Time Feature Engineering ---")
df10 = pd.DataFrame({
    'JoinDate': pd.to_datetime(['2022-01-15', '2023-07-10'])
})
df10['Year'] = df10['JoinDate'].dt.year
df10['Month'] = df10['JoinDate'].dt.month
df10['Day'] = df10['JoinDate'].dt.day
df10['Weekday'] = df10['JoinDate'].dt.day_name()
print(df10)

print("\n--- 11. Text Feature Engineering ---")
df11 = pd.DataFrame({
    'Review': ['Good product', 'Very bad experience', 'Average']
})
df11['Char_Count'] = df11['Review'].apply(len)
df11['Word_Count'] = df11['Review'].apply(lambda x: len(x.split()))
print(df11)
