import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# to read our data:

df = pd.read_csv("Dataset .csv")

# to display 5 rows:

print("First 5 rows: ")
print(df.head())

# shape

print("\n shape of dataset: ")
print(df.shape)

#coloumn:

print("\n enter coloumn: ")
print(df.columns)

#type of data:

print("\n Data type: ")
print(df.dtypes)

# missing values:
print("\n missing values: ")
print(df.isnull().sum())

#to handle missing values:

df["Cuisines"] = df["Cuisines"].fillna("unknown",inplace=True)

print("\n missing values after missing values: ")
print(df.isnull().sum())

# statictical summary

print("\n Aggregate statistics: ")
print(df["Aggregate rating"].describe())

#distribution

print("\n Rating the distribution: ")
print(df["Aggregate rating"].value_count().sort_index())

#histogram

plt.figure(figsize = (9,5))
plt.hist(df["aggregate rating"], bins=20)
plt.title("Distribution of Aggregate Rating")
plt.xlabel("Rating of distribution")
plt.ylabel("Number of restaurents")
plt.grid(True)
plt.show()



