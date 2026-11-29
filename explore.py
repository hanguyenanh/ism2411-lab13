# Question 1: A boolean filter checks whether each row meets a specific condition. It keeps the rows where the condition is True and removes the rows where the condition is False from the filtered result.
# Question 2: df["revenue"] returns a Series, while df[["revenue"]] returns a DataFrame with one column. This difference matters when we need to keep the table structure or use operations that require a DataFrame.
# Question 3: I would choose pandas because it allows me to repeat the same analysis automatically. Once I write the code, I can use it again with new data without manually repeating every step in Excel.

import pandas as pd

# Exercise 1

print("Exercise 1 - Load it")

df = pd.read_csv('data/retail_sales.csv')

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2

print("Exercise 2 - Filter by region")

south = df[df['region'] == 'South']

print(len(south))
print(south.head())

# Exercise 3

print("Exercise 3 - Top 5 by revenue")

top5 = df.sort_values('revenue', ascending=False).head(5)

print(top5)

# Exercise 4

print("Exercise 4 - Two-condition filter")

big_south = df[(df['region'] == 'South') & 
               (df['revenue'] > 1000)]

print(len(big_south))
print(big_south.head())

# Exercise 5

print("Exercise 5 - A new column")

df['per_unit'] = df['revenue'] / df['quantity']

print(df.head())
print(df['per_unit'].mean())

# Exercise 6

print("Exercise 6 - Unique values")

print(df['region'].unique())
print(df['region'].value_counts())

# Exercise 7

print("Exercise 7 - Select columns")

selected = df[['region', 'product', 'revenue']]

print(selected.shape)

# Exercise 8 

print("Exercise 8 - Save")

df.to_csv('data/explored.csv', index=False)

print("File saved successfully.")