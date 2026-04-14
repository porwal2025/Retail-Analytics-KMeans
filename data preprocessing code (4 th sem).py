import pandas as pd

data = pd.read_csv("retail_dataset.csv")

data = data.drop_duplicates()

data = data.dropna()

for col in data.columns:
    if data[col].dtype == "object":
        data[col] = data[col].str.strip()

numeric_cols = data.select_dtypes(include=['int64','float64']).columns

for col in numeric_cols:
    data[col] = data[col].fillna(data[col].mean())

data.to_csv("cleaned_retail_dataset.csv", index=False)

print(data.head())