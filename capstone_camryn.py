import pandas as pd

# LOAD DATA

df = pd.read_csv("data/capstone_it_helpdesk.csv")

print("SHAPE")
print(df.shape)

print("\nHEAD")
print(df.head())

print("\nINFO")
df.info()

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDESCRIBE")
print(df.describe())


"""
DATA QUALITY OBSERVATIONS

1. Opened Date has 27 missing values.
2. Channel has 120 missing values.
3. Satisfaction has 702 missing values.
4. Opened Date is stored as text and will need conversion to datetime.
5. Billed Amount is stored as text instead of a numeric type.
6. Negative Billed Amount values appear to represent service credits.
7. Category may contain capitalization, spacing, or spelling issues that
   must be checked with value_counts().
8. Duplicate rows may exist and should be investigated.
9. Resolution Hours contains an impossible value of 9999 hours
   (shown by describe()), which should be removed.
10. Column names contain spaces and capital letters and should be standardized.
"""

# Standardize column names

df.columns = df.columns.str.lower().str.replace(" ", "_")

print("\nCOLUMN NAMES")
print(df.columns)

# Parse opened_date into a real date format
# Bad dates will become NaT

df["opened_date"] = pd.to_datetime(
    df["opened_date"],
    errors="coerce"
)

print("\nMISSING DATES AFTER CONVERSION")
print(df["opened_date"].isna().sum())

# Remove rows missing opened_date
# We need a valid ticket date for analysis

df = df.dropna(subset=["opened_date"])

print("\nSHAPE AFTER DROPPING BAD DATES")
print(df.shape)

# Convert billed_amount from text to numeric

df["billed_amount"] = (
    df["billed_amount"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

print("\nBILLED AMOUNT DATA TYPE")
print(df["billed_amount"].dtype)

# Check negative billed amounts (service credits)

print("\nNEGATIVE BILLED AMOUNTS")
print((df["billed_amount"] < 0).sum())

# Remove impossible resolution hours
# 9999 hours is clearly not a real ticket

df = df[df["resolution_hours"] != 9999]

print("\nSHAPE AFTER REMOVING IMPOSSIBLE VALUES")
print(df.shape)

print("\nCATEGORY VALUES")
print(df["category"].value_counts())

# Clean category names

df["category"] = df["category"].str.strip().str.title()

print(df["category"].value_counts())

# Fill missing channel values

df["channel"] = df["channel"].fillna(
    df["channel"].mode()[0]
)

print(df["channel"].isna().sum())

# Fill missing satisfaction scores with median

df["satisfaction"] = df["satisfaction"].fillna(
    df["satisfaction"].median()
)

print(df["satisfaction"].isna().sum())

# Remove duplicates

print("Rows before:", len(df))

df = df.drop_duplicates()

print("Rows after:", len(df))

# Save cleaned file

df.to_csv(
    "data/clean_data.csv",
    index=False
)

print("\nClean data saved.")

print("\nFINAL SHAPE")
print(df.shape)

print("\nFINAL MISSING VALUES")
print(df.isnull().sum())
# DERIVED COLUMNS

df["month"] = df["opened_date"].dt.month

df["day_of_week"] = df["opened_date"].dt.day_name()

print("\nDESCRIPTIVE SUMMARY")
print(df.describe())

print("\nTICKETS BY CATEGORY")
print(df["category"].value_counts())