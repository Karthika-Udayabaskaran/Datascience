import pandas as pd


df=pd.read_csv("diamonds.csv")
print(df)

finding_null=df.isna().sum()
print(finding_null)


#Forward Fill -
# df.ffill(inplace=True)
# print(df)

#Backwardfill
# df.bfill(inplace=True)
# print(df)

#specific column

df["carat"]=df["carat"].fillna(df["carat"].mean())
print(df)

df["x"]= df["x"].fillna(df["carat"].mean())
print(df)