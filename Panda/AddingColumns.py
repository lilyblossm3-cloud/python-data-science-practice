import pandas as pd
import numpy as np

df = pd.DataFrame({
    'Name':   ['Ali', 'Sara', 'Rahim', 'Nadia', 'Karim', 'Tania'],
    'Marks':  [78, 45, 91, 55, 83, 67],
    'Absent': [2, 8, 1, 5, 3, 6]
})
#Add a Grade column — A if Marks >= 80, B if Marks >= 60, C if below 60 — use np.select
conditions = [
    df['Marks'] >= 80,
    df['Marks'] >= 60,

]
choices = ['A', 'B']

df['Grade'] = np.select(conditions, choices, default='C')
df['Status']=np.where(df['Absent']>5, 'At risk', 'Good')
df['Marks_percent']=(df['Marks']/100)*100
df=df.drop(columns=['Marks_percent'])
print(df)
