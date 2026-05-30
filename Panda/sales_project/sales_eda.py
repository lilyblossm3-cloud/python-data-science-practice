# Load the CSV and print shape, dtypes, first 5 rows, and check for nulls
# Add a Revenue column — Units * PricePerUnit
# Print total revenue per Region
# Print average revenue per Product
# Print the top 3 orders by Revenue
# Print how many orders each Salesperson made
# Add a Performance column — 'High' if Revenue >= 1500, otherwise 'Low'
# Print count of High vs Low performers per Region
# Print the Salesperson with the highest total Revenue
import pandas as pd
import numpy as np
df=pd.read_csv('sales.csv')
print("Shape\n", df.shape)
print("Dtypes\n", df.dtypes)
print("First 5 rows\n", df.head(5))
print("Check Null\n", df.isnull().sum())
df['Revenue']=df['Units'] * df['PricePerUnit']
print("Add Revenue column\n", df)
print("GroupBy per region\n", df.groupby('Region').Revenue.sum())
print("Average Revenue per product\n", df.groupby('Product').Revenue.mean())
print("Top 3 orders by Revenue\n", df.sort_values('Revenue', ascending=False).head(3))
print("Count orders by Salesperson/n", df.groupby('Salesperson').Product.count())
df['Performance']=np.where(df['Revenue']>=1500, 'High', 'Low')
print("Add Performance column\n", df)
print("High vs Low performers per region/n", df.groupby(['Region', 'Performance'])['OrderID'].count())
total = df.groupby('Salesperson')['Revenue'].sum()
print("Salesperson with highst total revenue/n", total.idxmax())
