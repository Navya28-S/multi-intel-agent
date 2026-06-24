import pandas as pd

df = pd.read_csv("dataset/reddit_data.csv")

print("Columns:")
print(df.columns)

print("\nFirst 5 Rows:")
print(df.head())

print("\nTotal Rows:")
print(len(df))