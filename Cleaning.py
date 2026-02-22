import pandas as pd

df = pd.read_csv("D:/Dream/Global Store/train.csv")

print("Missing Values:\n", df.isnull().sum())

df['Postal Code'].fillna(df['Postal Code'].median(), inplace=True)

print("Duplicate Rows:", df.duplicated().sum())
df.drop_duplicates(inplace=True)

df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)
df['Ship Date'] = pd.to_datetime(df['Ship Date'], dayfirst=True)

print("\nData Types After Conversion:\n", df.dtypes)

df.to_csv("cleaned_train.csv", index=False)

print("\nTask 02 Completed Successfully!")
