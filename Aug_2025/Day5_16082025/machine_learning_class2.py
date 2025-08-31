
import pandas as pd

df=pd.read_csv("diamonds.csv")

print("Before dropping")
print("----------------")
print(df)

print("After dropping")
print("----------------")

df.drop(["Unnamed: 0"],axis=1, inplace=True)
print(df)

#axis=1 == to remove column base removal
#inplace==change in the existing df
