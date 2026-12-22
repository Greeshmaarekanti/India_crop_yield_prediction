
# INDIA CROP YIELD PREDICTION - EDA

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. LOAD DATASET

df = pd.read_csv("crop_yield_dataset.csv.xls")

# Select India records only
df = df[df["Area"].astype(str).str.strip().str.lower() == "india"].copy()

# Convert numerical columns
numeric_cols = [
    "Year",
    "Value",
    "average_rainfall_mm_per_year",
    "pesticides_tonnes",
    "avg_temp"
]

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

sns.set_theme(style="whitegrid")

print("\nDATASET INFORMATION")
print(df.info())

print("\nFIRST FIVE RECORDS")
print(df.head())

#  CROP-WISE YIELD ANALYSIS
# Which crops have highest and lowest yield?

crop_yield = df.groupby("Item")["Value"].mean().sort_values(
    ascending=False
)

print("\nQ1. AVERAGE CROP YIELD")
print(crop_yield)

plt.figure(figsize=(12, 6))
crop_yield.plot(kind="bar")
plt.title("Average Yield by Crop in India")
plt.xlabel("Crop")
plt.ylabel("Average Yield")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

#  YEAR-WISE YIELD TRENDS
# How has crop yield changed over years?

year_yield = df.groupby("Year")["Value"].mean()

print("\nQ2. YEAR-WISE CROP YIELD")
print(year_yield)

plt.figure(figsize=(12, 5))
plt.plot(year_yield.index, year_yield.values, marker="o")
plt.title("India Crop Yield Trends Over Years")
plt.xlabel("Year")
plt.ylabel("Average Yield")
plt.tight_layout()
plt.show()


#  RAINFALL IMPACT
# How does rainfall affect crop yield?

rainfall_data = df.dropna(
    subset=["average_rainfall_mm_per_year", "Value"]
)

print("\nQ3. RAINFALL CORRELATION")
print(
    rainfall_data[
        ["average_rainfall_mm_per_year", "Value"]
    ].corr()
)

plt.figure(figsize=(9, 5))
sns.regplot(
    data=rainfall_data,
    x="average_rainfall_mm_per_year",
    y="Value",
    scatter_kws={"alpha": 0.5}
)
plt.title("Rainfall vs Crop Yield in India")
plt.xlabel("Average Rainfall (mm)")
plt.ylabel("Crop Yield")
plt.tight_layout()
plt.show()

#  TEMPERATURE IMPACT
# What is the relationship between temperature and yield?

temperature_data = df.dropna(
    subset=["avg_temp", "Value"]
)

print("\nQ4. TEMPERATURE CORRELATION")
print(temperature_data[["avg_temp", "Value"]].corr())

plt.figure(figsize=(9, 5))
sns.regplot(
    data=temperature_data,
    x="avg_temp",
    y="Value",
    scatter_kws={"alpha": 0.5}
)
plt.title("Temperature vs Crop Yield in India")
plt.xlabel("Average Temperature")
plt.ylabel("Crop Yield")
plt.tight_layout()
plt.show()


#  PESTICIDES IMPACT
# How does pesticide usage influence yield?

pesticide_data = df.dropna(
    subset=["pesticides_tonnes", "Value"]
)

print("\nQ5. PESTICIDE CORRELATION")
print(pesticide_data[["pesticides_tonnes", "Value"]].corr())

plt.figure(figsize=(9, 5))
sns.regplot(
    data=pesticide_data,
    x="pesticides_tonnes",
    y="Value",
    scatter_kws={"alpha": 0.5}
)
plt.title("Pesticide Usage vs Crop Yield in India")
plt.xlabel("Pesticides (Tonnes)")
plt.ylabel("Crop Yield")
plt.tight_layout()
plt.show()

# FINAL EDA SUMMARY

print("\nEDA COMPLETED SUCCESSFULLY!")
print("Total India Records:", len(df))
print("Total Crops:", df["Item"].nunique())
print("Year Range:", df["Year"].min(), "-", df["Year"].max())


# EDA INSIGHTS AND FINDINGS

print("\n========== EDA INSIGHTS ==========")

# Q1: Highest and Lowest Yield Crops

crop_avg = df.groupby("Item")["Value"].mean()

print("\n1. CROP-WISE INSIGHTS")

print("Highest Yield Crop:", crop_avg.idxmax())
print("Highest Average Yield:", crop_avg.max())

print("Lowest Yield Crop:", crop_avg.idxmin())
print("Lowest Average Yield:", crop_avg.min())


# Q2: Year-wise Yield Trend

year_avg = df.groupby("Year")["Value"].mean().dropna()

print("\n2. YEAR-WISE INSIGHTS")

print("First Year:", year_avg.index.min())
print("Last Year:", year_avg.index.max())

print("First Year Average Yield:", year_avg.iloc[0])
print("Last Year Average Yield:", year_avg.iloc[-1])

if year_avg.iloc[0] != 0:
    change = (
        (year_avg.iloc[-1] - year_avg.iloc[0])
        / abs(year_avg.iloc[0])
    ) * 100

    print("Overall Percentage Change:", round(change, 2), "%")


# Q3: Rainfall Correlation

rain_corr = df[
    ["average_rainfall_mm_per_year", "Value"]
].corr().iloc[0, 1]

print("\n3. RAINFALL INSIGHTS")
print("Rainfall Correlation:", round(rain_corr, 3))


# Q4: Temperature Correlation

temp_corr = df[
    ["avg_temp", "Value"]
].corr().iloc[0, 1]

print("\n4. TEMPERATURE INSIGHTS")
print("Temperature Correlation:", round(temp_corr, 3))


# Q5: Pesticide Correlation

pest_corr = df[
    ["pesticides_tonnes", "Value"]
].corr().iloc[0, 1]

print("\n5. PESTICIDE INSIGHTS")
print("Pesticide Correlation:", round(pest_corr, 3))


print("\n========== END OF EDA INSIGHTS ==========")
