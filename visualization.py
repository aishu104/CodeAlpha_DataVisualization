import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("books.csv")
df["Price"] = df["Price"].replace(r"[^0-9.]", "", regex=True)

df["Price"] = pd.to_numeric(df["Price"])
rating = {
    "One":1,
    "Two":2,
    "Three":3,
    "Four":4,
    "Five":5
}

df["Rating"] = df["Rating"].map(rating)
plt.figure(figsize=(8,5))

plt.hist(df["Price"])

plt.title("Price Distribution")

plt.xlabel("Price")

plt.ylabel("Books")

plt.show()

sns.countplot(x="Rating", data=df)

plt.title("Book Ratings")

plt.show()
sns.scatterplot(x="Rating", y="Price", data=df)

plt.title("Price vs Rating")

plt.show()
df.groupby("Rating")["Price"].mean().plot(kind="bar")

plt.title("Average Price by Rating")

plt.show()
sns.boxplot(y=df["Price"])

plt.title("Price Boxplot")

plt.show()