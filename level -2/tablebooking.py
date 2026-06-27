import pandas as pd
import matplotlib.pyplot as plt
import os

print(os.getcwd())

df = pd.read_csv("Dataset .csv")

print("------Percentage Analysis-------")
# table booking %
table_booking = df[" it has table booking"].value_counts(normalize=True)*100

print("\n Table booking percentage is: ")
print(table_booking)

#online delivery %

online_delivery = df["it has online delivery"].value_counts(normalize=True)*100

print("\n online delivery percentage is : ")
print(online_delivery)

# visualization

fig, axes = plt.subplots(1,2,figsie=(10,4))

table_booking.plot(kind = 'bar', ax = axes[0], color=['skyblue','red'])
axes[0].set_title("Table Booking Percentage")
axes[0].set_ylabel("% percentage")

axes[0].tick_params(axis='x', rotation=0)

#online delovery

online_delivery.plot(kind='bar', ax = axes[1], color=['green','orange'])
axes[1].set_title("online delvery percentage")

axes[1].set_ylabel("% percentage")
axes[1].tick_params(axis='x',rotation=0)

plt.tight_layout()
plt.show()

#average ratings:

print("\n Average rating of restaurents:")

avg_rating = df.groupby(" it has table booking")["Aggregate rating"].mean()
print(avg_rating)

#visulaization

#table_booking
plt.figure(figsize=(6,4))

avg_rating.plot(kind='bar',color=['pink','blue'])
plt.title("Average rating of table booking: ")
plt.ylabel("average rating")
plt.xticks(rotation=0)
plt.show()

#online_delivery

avg_rating_online = df.groupby("it has online delivery")["Aggregate rating"].mean()

plt.figure(figsize=(6,4))
avg_rating_online.plot(kind='bar',color=['yellow','purple'])
plt.title('average raing if online delivery')
plt.ylabel("average rating")
plt.xticks(rotation=0)
plt.show()

# online delivery vs price:

print("\n online deliery by price")

delivery_price = pd.crosstab(df["Price range"],df["it has online delivery"],normalize='index')*100

print(delivery_price)

delivery_price.plot(king='bar',figsize=(8,5))

plt.title("online delivery by price")
plt.xlabel("% percentage")
plt.ylabel("price range")
plt.xticks(rotation=0)
plt.show()

