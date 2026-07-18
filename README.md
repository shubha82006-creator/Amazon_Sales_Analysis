#  Amazon Sales Analysis

##  Project Overview

This project performs **Exploratory Data Analysis (EDA)** on an Amazon products dataset using **Python, Pandas, Matplotlib, and Seaborn**. The objective is to uncover insights into product pricing, discounts, ratings, reviews, and categories through data visualization.

---

##  Project Structure

```
Amazon_Sales_Analysis/
│
├── Dataset/
│   └── amazon.csv
│
├── Images/
│   ├── category_distribution.png
│   ├── rating_distribution.png
│   ├── discount_distribution.png
│   ├── actual_price_distribution.png
│   ├── discounted_price_distribution.png
│   ├── top_rated_products.png
│   ├── top_reviewed_products.png
│   ├── rating_vs_discount.png
│   ├── correlation_heatmap.png
│   ├── top_expensive_products.png
│   ├── top_discount_products.png
│   └── missing_values.png
│
├── amazon_sales_analysis.py
├── requirements.txt
└── README.md
```

---

##  Dataset Information

- **Dataset:** Amazon Products Dataset
- **Rows:** 1,465
- **Columns:** 16

### Features

- Product Name
- Category
- Actual Price
- Discounted Price
- Discount Percentage
- Rating
- Rating Count
- Review Title
- Review Content
- Product Link
- Image Link

---

##  Data Preprocessing

- Removed ₹ symbol from price columns
- Removed commas from numeric values
- Converted prices and ratings to numeric format
- Handled missing values
- Checked duplicate records
- Generated summary statistics

---

##  Visualizations

-  Product Category Distribution
-  Rating Distribution
-  Discount Distribution
-  Actual Price Distribution
-  Discounted Price Distribution
-  Top Rated Products
-  Top Reviewed Products
-  Rating vs Discount Scatter Plot
-  Correlation Heatmap
-  Top Expensive Products
-  Top Discounted Products
-  Missing Values Analysis

---

##  Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

---

##  Installation

```bash
pip install -r requirements.txt
```

---

##  Run the Project

```bash
python amazon_sales_analysis.py
```

---

##  Key Insights

- Most products are highly discounted.
- Product ratings are generally above 4.0.
- Electronics dominate the dataset.
- Higher prices do not always correspond to higher ratings.
- Customer review counts vary significantly across products.

---

## Sample Output

All generated charts are stored in the **Images/** folder.

---

## Author

**Shubhamangala C**

GitHub: https://github.com/shubha82006-creator