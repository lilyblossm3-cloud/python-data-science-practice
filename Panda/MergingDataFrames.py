import pandas as pd

students = pd.DataFrame({
    'ID':    [1, 2, 3, 4, 5],
    'Name':  ['Ali', 'Sara', 'Rahim', 'Nadia', 'Karim'],
    'Marks': [78, 45, 91, 55, 83]
})

cities = pd.DataFrame({
    'ID':   [1, 2, 3, 6],
    'City': ['Dhaka', 'Chittagong', 'Dhaka', 'Sylhet']
})
print(pd.merge(students, cities, on='ID', how='inner'))
# only 1 2 3 appear as it is intersection so common id's are remain
print(pd.merge(students, cities, on='ID', how='left'))
#only 1 2 3 4 5 appear as it is left so intersection and 4 5 remain
print(pd.merge(students, cities, on='ID', how='outer'))
# all 6 rows appear as it is outer join
outer_table=pd.merge(students, cities, on='ID', how='outer')
print(outer_table[outer_table['City'].isnull()])
