import pandas as pd

"""Read the csv file from  and we print it """

print("COMPLETE DATA")
print("-------------")
pd.set_option("display.max_columns",None)
df =pd.read_csv("diamonds.csv")
#print(df)
#
#
# print("READ COLUMN NAMES ALONE")
# print("-----------------------")
#
# columns= df.columns
# print(columns)
#
# print("READ DATATYPES OF EACH COLUMN")
# print("-----------------------------")
#
# coldt=df.dtypes
# print(coldt)
#
#
#
# print("GET GENERAL INFO ABOUNT THE DATASET")
# print("----------------------------------")
#
# datainfo =df.info()
# print(datainfo)

#
# print("DESCRIPTION OF NUMERICAL COLUMN")
# print("-------------------------------")
#
# desc=df.describe()
# print(desc)

#
# print("READING SINGLE COLUMN")
# print("---------------------")
# single=df['carat']
# print(single)
#
# print("READING MULTIPLE COLUMN")
# print("---------------------")
#
# mul=df[['carat','cut','x']]
# print(mul)
#
# print("READ TOP 5 ROWS")
# print("---------------")
# top5=df.head()
# print(top5)
#
#
# print("LAST 5 ROWS")
# print("---------------")
# tail=df.tail()
# print(tail)
#
# print("READ TOP 20 ROWS")
# print("---------------")
# top20=df.head(20)
# print(top20)

# print("LAST 15 ROWS")
# print("---------------")
# tail=df.tail(15)
# print(tail)



# print("PRINT SPECIFIC NUMBER OF ROWS-USING PYTHON")
# """Only 10 to 19th value will be printed"""
# print("-----------------------------")
#
# spec=df[10:20]
# print(spec)
#
#
# print("PRINT SPECIFIC NUMBER OF ROWS-USING LOCATOR")
# """Locator will include the 20th value also"""
# print("-----------------------------")
#
# spec=df.loc[10:20]
# print(spec)
#
# print("PRINT SPECIFIC NUMBER OF ROWS- only 2 columns")
# print("-----------------------------")
# spec=df.loc[10:20,["carat","cut","x"]]
# print(spec)


print("PRINT SPECIFIC NUMBER OF ROWS& COLUMN USING I LOCATOR")
print("-----------------------------")
ispec=df.iloc[10:20,1:6]
print(ispec)