import pandas as pd

df=pd.DataFrame({
     'Name':['Ali','Sara','Rahim','Nadia', 'Karim'],
    'Marks':[78, 45, 91, 55, 83],
    'City':['Dhaka', 'Chittagong', 'Dhaka', 'Sylhet', 'Dhaka'],
    'Passed':[True, False, True, False, True]
 })
print(df.shape)
print(df.dtypes)
print(df.head(3))
print(df.info())
print(df.describe())
print(df['Name'])
print(df[['Name','Marks']])
print(df.loc[2])
print(df.loc[1, 'City'])
print(df.iloc[1, 2])
print(df[df['City']=='Dhaka'])
print(df[(df['Passed']) &  (df['Marks']>80)])
print(df.loc[1:3, 'Marks':'City'])