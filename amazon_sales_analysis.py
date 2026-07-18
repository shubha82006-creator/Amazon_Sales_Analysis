import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
plt.style.use("ggplot")

plt.rcParams["figure.facecolor"] = "#F3F3F3"
plt.rcParams["axes.facecolor"] = "white"
plt.rcParams["axes.edgecolor"] = "#232F3E"
plt.rcParams["axes.labelcolor"] = "#232F3E"
plt.rcParams["text.color"] = "#232F3E"
plt.rcParams["xtick.color"] = "#232F3E"
plt.rcParams["ytick.color"] = "#232F3E"
plt.rcParams["grid.alpha"] = 0.3
AMAZON_ORANGE = "#FF9900"
AMAZON_BLUE = "#146EB4"
AMAZON_DARK = "#232F3E"
AMAZON_GRAY = "#37475A"
AMAZON_BG = "#F3F3F3"

# Create images folder
os.makedirs("Images", exist_ok=True)

# -------------------------------
# Load Dataset
# -------------------------------
df = pd.read_csv("Dataset/amazon.csv")
print(df["rating"].head(10))
print(df["rating"].dtype)
print(df["rating"].isna().sum())

print("="*60)
print("AMAZON PRODUCT ANALYSIS")
print("="*60)

print("\nFirst 5 Rows")
print(df.head())

print("\nDataset Shape")
print(df.shape)

print("\nColumns")
print(df.columns)

print("\nMissing Values")
print(df.isnull().sum())

print("\nDuplicate Rows:", df.duplicated().sum())

# -------------------------------
# Data Cleaning
# -------------------------------

# Remove ₹ and commas from price columns
df["discounted_price"] = (
    df["discounted_price"]
    .astype(str)
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
)

df["actual_price"] = (
    df["actual_price"]
    .astype(str)
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
)

# Remove % from discount column
df["discount_percentage"] = (
    df["discount_percentage"]
    .astype(str)
    .str.replace("%", "", regex=False)
)

# Convert to numeric
df["discounted_price"] = pd.to_numeric(df["discounted_price"], errors="coerce")
df["actual_price"] = pd.to_numeric(df["actual_price"], errors="coerce")
df["discount_percentage"] = pd.to_numeric(df["discount_percentage"], errors="coerce")
df["rating"] = pd.to_numeric(df["rating"], errors="coerce")

# Rating count contains commas
df["rating_count"] = (
    df["rating_count"]
    .astype(str)
    .str.replace(",", "", regex=False)
)

df["rating_count"] = pd.to_numeric(df["rating_count"], errors="coerce")

# Fill missing numeric values
df.fillna({
    "rating": df["rating"].median(),
    "rating_count": 0,
    "discount_percentage": df["discount_percentage"].median(),
    "actual_price": df["actual_price"].median(),
    "discounted_price": df["discounted_price"].median()
}, inplace=True)

print("\nData Types After Cleaning")
print(df.dtypes)

print("\nSummary Statistics")
print(df.describe())

print("\nCleaning Completed Successfully!")

plt.figure(figsize=(8,8))

df["category"].value_counts().head(10).plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.ylabel("")
plt.title("Top 10 Product Categories")

plt.tight_layout()
plt.savefig("Images/category_distribution.png", dpi=300)
plt.show()

plt.figure(figsize=(8,8), facecolor="#F3F3F3")

df["category"].value_counts().head(10).plot(
    kind="pie",
    autopct="%1.1f%%",
    colors=[
        "#FF9900",
        "#146EB4",
        "#232F3E",
        "#37475A",
        "#F7CA18",
        "#6AA84F",
        "#6FA8DC",
        "#E69138",
        "#76A5AF",
        "#999999"
    ]
)

plt.hist(
    df["rating"],
    bins=10,
    color="#146EB4",
    edgecolor="white"
)

plt.hist(
    df["discount_percentage"],
    bins=20,
    color="#FF9900",
    edgecolor="white"
)

plt.hist(
    df["actual_price"],
    bins=30,
    color="#232F3E",
    edgecolor="white"
)
# -------------------------------
# Top 10 Highest Rated Products
# -------------------------------

top_rated = df.sort_values(by="rating", ascending=False).head(10)

print(top_rated[["product_name","rating"]])
plt.figure(figsize=(12,6), facecolor="#F3F3F3")

top_rated = df.sort_values("rating", ascending=False).head(10)

labels = top_rated["product_name"].str[:40] + "..."

plt.figure(figsize=(14,8))

plt.barh(
    labels,
    top_rated["rating"],
    color="#146EB4"
)

plt.xlabel("Rating")
plt.title("Top 10 Highest Rated Products")
plt.tight_layout()
plt.savefig("Images/top_rated_products.png", dpi=300)
plt.show()



    
top_reviewed = df.sort_values(by="rating_count", ascending=False).head(10)

plt.figure(figsize=(12,6), facecolor="#F3F3F3")

plt.barh(
    top_reviewed["product_name"],
    top_reviewed["rating_count"],
    color="#FF9900"
)

plt.title("Top 10 Most Reviewed Products")
plt.xlabel("Rating Count")

plt.tight_layout()
plt.savefig("Images/top_reviewed_products.png", dpi=300)
plt.show()

plt.scatter(
    df["discount_percentage"],
    df["rating"],
    color="#232F3E",
    alpha=0.7
)

sns.heatmap(
    df[
        [
            "actual_price",
            "discounted_price",
            "discount_percentage",
            "rating",
            "rating_count"
        ]
    ].corr(),
    annot=True,
    cmap="YlOrBr"
)

top_expensive = df.sort_values(by="actual_price", ascending=False).head(10)

plt.figure(figsize=(12,6), facecolor="#F3F3F3")

plt.barh(
    top_expensive["product_name"],
    top_expensive["actual_price"],
    color="#232F3E"
)

plt.title("Top 10 Most Expensive Products")
plt.xlabel("Actual Price")

plt.tight_layout()
plt.savefig("Images/top_expensive_products.png", dpi=300)
plt.show()

top_discount = df.sort_values(by="discount_percentage", ascending=False).head(10)

plt.figure(figsize=(12,6), facecolor="#F3F3F3")

plt.barh(
    top_discount["product_name"],
    top_discount["discount_percentage"],
    color="#FF9900"
)

plt.title("Top 10 Highest Discounted Products")
plt.xlabel("Discount Percentage")

plt.tight_layout()
plt.savefig("Images/top_discount_products.png", dpi=300)
plt.show()

df.isnull().sum().plot(
    kind="bar",
    color="#146EB4"
)

