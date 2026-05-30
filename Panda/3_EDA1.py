import pandas as pd

df = pd.read_csv('students.csv')

#Shape and structure
print(df.shape)
print(df.dtypes)
print(df.head())

#Check for missing values
print(df.isnull().sum())   # count of nulls per column

#Basic stats
print(df.describe())

#Value counts — how many students per city
print(df['City'].value_counts())
print(df[df.isnull().any(axis=1)])
df_clean=df.dropna()
print(df_clean.shape)
df_filled=df.copy()
average=df['Marks'].mean()
df_filled['Marks']=df_filled['Marks'].fillna(average)
print(df_filled['Marks'])
df_filled['City']=df_filled['City'].fillna('Unknown')
print(df_filled['City'])
print(df_filled.isnull().sum())