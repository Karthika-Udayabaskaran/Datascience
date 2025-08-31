import pandas as pd

df=pd.read_csv("house_price_bd.csv")
print(df)

column_name =df.columns
print(column_name)

#df.drop(['title'],axis=1,inplace=True)

print(df["Price_in_taka"])

#df['Price_in_taka']=df['Price_in_taka'].replace({"৳":"",",":""},regex=True).astype(float)
df['Price_in_taka']=df['Price_in_taka'].replace({r"[^\d.]" :""},regex=True).astype(float)
print(df['Price_in_taka'])

