import pandas as pd
import folium
import matplotlib.pyplot as plt
import os

print(os.getcwd())
df = pd.read_csv("Dataset .csv")

restaurant_map = folium.Map(
    location=[df['Latitude'].mean(),
              df['Longitude'].mean()],
    zoom_start=5
)

for _, row in df.iterrows():

    folium.Marker(
        location=[row['Latitude'],
                  row['Longitude']],
        popup=f"{row['Restaurant Name']}<br>Rating: {row['Aggregate rating']}"
    ).add_to(restaurant_map)

restaurant_map.save("restaurant_map.html")

print("Restaurant map saved as restaurant_map.html")

# ====================================
# 2. Distribution of Restaurants
# ====================================

city_counts = df['City'].value_counts()

print("\nTop 10 Cities:")
print(city_counts.head(10))

plt.figure(figsize=(10,5))
city_counts.head(10).plot(kind='bar')

plt.title("Top 10 Cities by Number of Restaurants")
plt.xlabel("City")
plt.ylabel("Number of Restaurants")

plt.xticks(rotation=45)
plt.show()

# ====================================
# 3. Correlation Between Location and Rating
# ====================================

lat_corr = df['Latitude'].corr(df['Aggregate rating'])
lon_corr = df['Longitude'].corr(df['Aggregate rating'])

print("\nCorrelation Results")
print("Latitude vs Rating :", lat_corr)
print("Longitude vs Rating:", lon_corr)

# Scatter Plot

plt.figure(figsize=(8,5))

plt.scatter(
    df['Latitude'],
    df['Aggregate rating'],
    alpha=0.5
)

plt.title("Latitude vs Restaurant Rating")
plt.xlabel("Latitude")
plt.ylabel("Aggregate Rating")

plt.show()