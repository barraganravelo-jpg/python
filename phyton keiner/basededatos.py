import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('superstore.csv', encoding= 'latin-1')

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])
df["Hour"] = df["Order Date"].dt.hour
df["Day"] = df["Order Date"].dt.day
df["Month"] = df["Order Date"].dt.month
df["Year"] = df["Order Date"].dt.year

data = df.sort_values(by='Sales')
data = data.tail(30)

plt.figure(figsize=(10, 5))

sns.barplot(x='Product Name', y='Sales', data=data)
plt.title('Top 10 Sales by Product Name')
plt.xlabel('Sales')
plt.xticks(rotation=90)
plt.ylabel('Product Name')
plt.show()

