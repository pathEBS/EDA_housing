# import pandas to handle data manipulation and analysis
import pandas as pd

# import matplotlib to create visualizations and plots
import matplotlib.pyplot as plt

# read the housing data from a CSV file into a pandas DataFrame
df = pd.read_csv('housing.csv')

# display the first few rows of the DataFrame to understand the structure of the data
df.head(10)

# check for missing values in the DataFrame by summing the number of null values in each column
df.isnull().sum()

# create a histogram to visualize the distribution of the "median_house_value" column in the DataFrame
plt.hist(df["median_house_value"], bins=50, color="steelblue", edgecolor="black")
plt.title("Distribution of house prices")
plt.xlabel("House value")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# create a histogram to visualize the distribution of the "median_income" column in the DataFrame
df["income_group"] = pd.cut(df["median_income"],  # pd.cut is used to place each observation into an income range.
                             bins=[0, 2, 4, 6, 8, 10, 16])

# create a new column "income_group" in the DataFrame by categorizing the "median_income" column into 5 equal-width bins
mean_per_group = df.groupby("income_group", observed=True)["median_house_value"].mean()

# create a bar plot to visualize the average house price for each income group using the "mean_per_gruop" Series
plt.figure(figsize=(8, 5))
mean_per_group.plot(kind="bar", color="seagreen")
plt.title("Average price per income group")
plt.xlabel("Income group")
plt.ylabel("Average price")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# count the number of houses in each category of the "Ocean Proximity" column and print the result
grouped = df.groupby("ocean_proximity")["median_house_value"]

means = grouped.mean().sort_values()
counts = grouped.count()

ax = means.plot(kind="bar", color="skyblue")
plt.xlabel("Ocean Proximity")
plt.ylabel("Average house value")
plt.title("Average house value by ocean proximity")
plt.xticks(rotation=0)

# Add count labels on each bar
for i, (category, mean_val) in enumerate(means.items()):
    count_val = counts[category]
    plt.text(i, mean_val, f"n={count_val}", ha='center', va='bottom', fontsize=10)

plt.show()