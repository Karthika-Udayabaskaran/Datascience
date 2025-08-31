import pandas as pd
from matplotlib.cbook import simple_linear_interpolation
from sklearn.impute import SimpleImputer
from statsmodels.genmod.families.varfuncs import constant

df=pd.read_csv("diamonds.csv")
print(df)

#simple imputer will take mean for that specific cols- is applicable only for numeric cols
# simple_imputer_objects= SimpleImputer()
# df['carat']=simple_imputer_objects.fit_transform(df[['carat']])
# print(df)

# #most frequently used value
# simple_imputer_objects=SimpleImputer(strategy="most_frequently")
# df['carat']=simple_imputer_objects.fit_transform(df[['carat']])
# print(df)

#constant
simple_imputer_objects=SimpleImputer(strategy='constant',fill_value=100)
df['carat']=simple_imputer_objects.fit_transform(df[['carat']])
print(df)
# what other strategy