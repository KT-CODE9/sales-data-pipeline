import pandas as pd

# Extract
data = pd.read_csv("messy_sales.csv")

# Transform
data = data.drop_duplicates()
data["customer"] = data["customer"].str.strip().str.title()
data["status"] = data["status"].str.strip().str.title()
data["amount"] = pd.to_numeric(data["amount"], errors="coerce")
data = data.dropna(subset=["amount"])

data.to_csv("cleaned_sales.csv", index=False)
print(data)