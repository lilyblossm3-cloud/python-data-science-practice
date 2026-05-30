import pandas as pd

df = pd.DataFrame({
    'Name':       ['Ali', 'Sara', 'Rahim', 'Nadia', 'Karim', 'Tania', 'Rafi', 'Luna'],
    'City':       ['Dhaka', 'Chittagong', 'Dhaka', 'Sylhet', 'Dhaka', 'Chittagong', 'Sylhet', 'Dhaka'],
    'Department': ['Science', 'Arts', 'Science', 'Arts', 'Commerce', 'Science', 'Commerce', 'Arts'],
    'Marks':      [78, 45, 91, 55, 83, 67, 72, 88]
})
# Print average marks per City
# Print total marks per Department using sum
# Print count of students per City
# Print mean, max, min for Marks grouped by Department using agg
# Print average marks grouped by both City and Department
# print(df.groupby('City').Marks.mean())
# print(df.groupby('Department').Marks.sum())
# print(df.groupby('City').Name.count())
# print(df.groupby('Department').Marks.agg(['mean', 'max', 'min']))
# print(df.groupby(['City', 'Department']).Marks.mean())

print(df.sort_values('Marks', ascending=False))
print(df.sort_values('Marks', ascending=False).head(3))
print(df.sort_values(['City', 'Marks'], ascending=[True, False]))
print(df.groupby('Department').Marks.min())
df_sorted = df.sort_values('Marks')
print(df_sorted.groupby('Department').first())