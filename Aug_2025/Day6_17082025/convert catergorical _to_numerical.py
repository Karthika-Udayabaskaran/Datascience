import  pandas as pd
import numpy as np
df=pd.read_csv("diamonds.csv")



df['cut']=df['cut'].map({"Ideal":1 ,"Premium":2 ,"Good":3 ,np.nan:0 ,"Very Good" : 5 , "Fair": 6})

print(df)


cut_details=df['cut'].unique()
print(cut_details)