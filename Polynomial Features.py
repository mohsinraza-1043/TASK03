import pandas as pd
import numpy as np

from sklearn.preprocessing import PolynomialFeatures

df = pd.DataFrame({'x': [1, 2, 3]})

poly = PolynomialFeatures(degree=2, include_bias=False)
poly_features = poly.fit_transform(df)

df_poly = pd.DataFrame(poly_features, columns=poly.get_feature_names_out(['x']))
print(df_poly)
