import  pandas as pd
from sklearn.preprocessing import StandardScaler, MinMaxScaler

df= pd.read_csv("diamonds.csv")

# ss_obj=StandardScaler()
# df['con_price']=ss_obj.fit_transform(df[['price']])
# print(df[['price', 'con_price']])
#

mm_obj=MinMaxScaler()
df['con_price']=mm_obj.fit_transform(df[['price']])
print(df[['price', 'con_price']])
