import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import OrdinalEncoder
df=pd.read_csv("diamonds.csv")

#print(df)
# le =LabelEncoder()
# df['cut']=l_e.fit_transform(df['cut'])
# print(df)
#
# print(l_e.classes_)


# o_e =OrdinalEncoder()
# df['cut']=o_e.fit_transform(df[['cut']])
# print(df)
#


# LabelEncoder → numbers, but implies fake order.
#
# OrdinalEncoder → numbers with real order (rank).
#
# OneHotEncoder → separate columns, no order, best for most ML models.

