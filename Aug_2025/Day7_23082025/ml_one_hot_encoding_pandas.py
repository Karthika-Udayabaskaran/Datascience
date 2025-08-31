from unittest.mock import inplace

import  pandas as pd

df= pd.read_csv("diamonds.csv")

encoaded_df =pd.get_dummies(df['cut'])

print(encoaded_df)

final_df =pd.concat([df,encoaded_df],axis=1)
final_df.drop("cut",axis=1, inplace=True)

print(final_df)