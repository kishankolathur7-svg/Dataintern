import pandas as pd

df = pd.read_csv("Dataset.csv")

# Descriptive analysis

print("------Descriptive Analysis--------")
print(df.describe())

numerical_cols=df.select_dtypes(includes=['int64','float64']).columns

for col in numerical_cols:
    print(f"\nColoumn: {col}")
    print("Mean", df[col].mean())
    print("Median",df[col.median])
    print("Standard Deviation: ",df[col].std())

    #distribution with country codes

    categorical_cols = ["Country Code","City","Cuisines"]
    
    for col in categorical_cols:
        if col in df.coloumns:
            print("\n======Distribution of cols====")
            print(df[col].value_counts)

    if "cuisines" in df.columns:
        print("\n===== Top 10 CUISINES=======")
        top_cuisines = df["Cuisines"].val_count().head(10) 
        print(top_cuisines)

# top cities
if "city" in df.columns:
    print("=====Top 10 Cities======")
    top_cities = df["cities"].val_count().head(10)
    print(top_cities)

