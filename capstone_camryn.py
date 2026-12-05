"""
ISM2411 Capstone —  help deskAnalysis
Author: Camryn Varnadoe
Date:   12/5/2026

Business Questions:
1. Which ticket types take longest, and which miss their deadline most?
2. Which support channel has the happiest clients?
3. Which day of the week is busiest, and did anything unusual happen in the fall?

AI Disclosure: [What, if anything, you used AI for]
I used AI to help me understand the mistakes I had made in my code. AI assisted me in correcting my
errors and improving my code. I also used AI when I got stuck and did not know how to procede, it 
pushed me in the right direction so I could understand what I needed to do next. 
"""


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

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

# ── BUSINESS QUESTION 1 ──
# Which ticket types take longest?

avg_resolution = (
    df.groupby("category")["resolution_hours"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8,5))
avg_resolution.plot(kind="bar")

plt.title("Average Resolution Hours by Ticket Category")
plt.xlabel("Ticket Category")
plt.ylabel("Average Resolution Hours")

plt.tight_layout()

plt.savefig(
    "charts/question1_resolution_by_category.png",
    dpi=150,
    bbox_inches="tight"
)

plt.close()

# Which ticket types miss their deadline most?

df["missed_deadline"] = df["billed_amount"] < 0

deadline_rates = (
    df.groupby("category")["missed_deadline"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8,5))
deadline_rates.plot(kind="bar", color="red")

plt.title("Missed Deadline Rate by Ticket Category")
plt.xlabel("Ticket Category")
plt.ylabel("Rate")

plt.tight_layout()

plt.savefig(
    "charts/question1_deadline_rate.png",
    dpi=150,
    bbox_inches="tight"
)

plt.close()

# ── BUSINESS QUESTION 2 ──
# Which support channel has the happiest clients?

channel_sat = (
    df.groupby("channel")["satisfaction"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8,5))
channel_sat.plot(kind="bar", color="green")

plt.title("Average Satisfaction by Support Channel")
plt.xlabel("Support Channel")
plt.ylabel("Average Satisfaction")

plt.tight_layout()

plt.savefig(
    "charts/question2_satisfaction.png",
    dpi=150,
    bbox_inches="tight"
)

plt.close()

# ── BUSINESS QUESTION 3 ──
# Which day of the week is busiest?

tickets_by_day = df["day_of_week"].value_counts()

plt.figure(figsize=(8,5))
tickets_by_day.plot(kind="bar")

plt.title("Tickets Opened By Day Of Week")
plt.xlabel("Day")
plt.ylabel("Number Of Tickets")

plt.tight_layout()

plt.savefig(
    "charts/question3_day_of_week.png",
    dpi=150,
    bbox_inches="tight"
)

plt.close()

df.to_csv(
    "data/clean_data.csv",
    index=False
)

print("\nCapstone complete.")
