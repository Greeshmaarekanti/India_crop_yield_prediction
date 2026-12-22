import pandas as pd

df = pd.read_csv("crop_yield_dataset.csv.xls")

print("Dataset loaded successfully!")
print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())