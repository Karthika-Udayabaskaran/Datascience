import pandas as pd

df= pd.read_csv("diamonds.csv")

dupli=df[df.duplicated()]
print(dupli)

#
# print("REMOVED DUPLICATES")
# print("-------------------")
# df.drop_duplicates(inplace=True)
# print(df)
#
# print("AFTER REMOVAL")
# print("-------------")
#
# dupli=df[df.duplicated()]
# print(dupli)
#
# #All duplicates will be displayed
# dupli=df[df.duplicated(keep=False)]
# print(dupli)
#
# #last duplicate value will be removed
# dupli=df[df.duplicated(keep="last")]
# print(dupli)


print("REMOVED DUPLICATES")
print("-------------------")
df.drop_duplicates(keep=False,inplace=True)
print(df)