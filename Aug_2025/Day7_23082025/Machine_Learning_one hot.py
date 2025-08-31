from unittest.mock import inplace

import  pandas as pd
from sklearn.decomposition import sparse_encode

from sklearn.preprocessing import OneHotEncoder

df=pd.read_csv("diamonds.csv")

# one_hot_encoder_obj =OneHotEncoder()
#
# encoded_result=one_hot_encoder_obj.fit_transform(df[['cut']])
#
# print(encoded_result)



one_hot_encoder_obj =OneHotEncoder(sparse_output =False)

encoded_result=one_hot_encoder_obj.fit_transform(df[['cut']])
print(encoded_result)


new_df =pd.DataFrame(encoded_result,columns=one_hot_encoder_obj.get_feature_names_out())
print(new_df)

final_df =pd.concat([df, new_df],axis=1)
final_df.drop("cut", axis=1, inplace=True)
print(final_df)