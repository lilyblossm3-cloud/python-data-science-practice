import pandas as pd
df=pd.DataFrame({
    'Name':['Alice','Bob','Carol'],
    'Age':[23,31, 19],
    'Height':[170, 155, 162],
                 })
import numpy as np
arr=np.array([[23, 170], [31, 155], [19, 162]])
df2=pd.DataFrame(arr, columns=['Age','Height'])

#df3=pd.read_csv('data.csv')

print(df)
print(df.shape)
print(df.dtypes)
print(df.head(2))
print(df.tail(2))
print(df.info())
print(df.describe())
