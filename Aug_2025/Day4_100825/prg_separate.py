

#catergory the data as numeric and categorical 

import pandas as pd

df =pd.read_csv("diamonds.csv")
#print(df)

column=df.columns

numeric_columns=[]
categorical_columns=[]

for col in column:
    if df[col].dtype == "O":
        categorical_columns.append(col)
    else:
        numeric_columns.append(col)
        
print(categorical_columns)
print(numeric_columns)



        
