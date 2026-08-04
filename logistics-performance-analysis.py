# Import Libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Display all columns in console output
pd.set_option('display.max_columns', None)

# Load Dataset
fedex_df = pd.read_csv('data/SCMS_Delivery_History_Dataset.csv')
print('The dataset has be loaded')

# Dataset First Look
print(fedex_df.head(10))

# Dataset Rows & Columns count
print(fedex_df.shape)


# Dataset Info
fedex_df.info()


# Dataset Duplicate Value Count
print(fedex_df.duplicated().sum())


# Missing Values/Null Values Count
print(fedex_df.isnull().sum())

# Visualizing the missing values
missing = fedex_df.isnull().mean() * 100
missing = missing[missing > 0]

plt.figure(figsize=(12,5))
missing.sort_values().plot(kind='bar')
plt.title("Missing Value Percentage per Column")
plt.xlabel("Percentage (%)")
plt.show()


# Dataset Columns
print(fedex_df.columns)


# Dataset Describe
print(fedex_df.describe(include='all'))

# Check Unique Values for each variable.
print(fedex_df.nunique())

# Data Wrangling
#1-Clean Column Names
fedex_df.columns = fedex_df.columns.str.replace(" ", "_").str.lower()
print(fedex_df.columns)

#Convert Date Columns
date_cols = ["pq_first_sent_to_client_date", "po_sent_to_vendor_date",
             "scheduled_delivery_date", "delivered_to_client_date", "delivery_recorded_date"]

for col in date_cols:
    if col in fedex_df.columns:
        fedex_df[col] = pd.to_datetime(fedex_df[col], format='mixed', errors='coerce')

fedex_df.info()

#Convert Numeric Columns
num_cols = ["line_item_quantity", "line_item_value",
            "pack_price", "unit_price", "weight_(kilograms)", "freight_cost_(usd)"]

for col in num_cols:
    if col in fedex_df.columns:
        fedex_df[col] = pd.to_numeric(fedex_df[col], errors="coerce")

fedex_df.info()

#Lead Time(in Days)
fedex_df["lead_time"] = (fedex_df["delivered_to_client_date"] - fedex_df["po_sent_to_vendor_date"]).dt.days

#On-Time Delivery Flag
fedex_df["on_time"] = np.where(
    fedex_df["delivered_to_client_date"] <= fedex_df["scheduled_delivery_date"], 1, 0)

print(fedex_df.columns.tolist())

#Basic KPIs
print("Total Shipments:", len(fedex_df))
print("Average Lead Time:", fedex_df["lead_time"].mean())
print("On-Time Delivery Rate:", fedex_df["on_time"].mean())

#Converting 'Weight_(kilogram)' and 'freight_cost_(usd)' datatype from 'Object' to 'float'
# Clean Weight (Kilograms)
fedex_df['weight_(kilograms)'] = (
    fedex_df['weight_(kilograms)']
    .astype(str)
    .str.replace(",", "")                # remove commas
    .str.replace("$", "")                # remove currency symbols (just in case)
    .str.extract(r'(\d*\.?\d+)')          # extract numeric part only
)

fedex_df['weight_(kilograms)'] = pd.to_numeric(fedex_df['weight_(kilograms)'], errors='coerce')

# Clean Freight Cost (USD)
fedex_df['freight_cost_(usd)'] = (
    fedex_df['freight_cost_(usd)']
    .astype(str)
    .str.replace(",", "")
    .str.replace("$", "")
    .str.extract(r'(\d*\.?\d+)')          # extract only digits + decimals
)

fedex_df['freight_cost_(usd)'] = pd.to_numeric(fedex_df['freight_cost_(usd)'], errors='coerce')

#Verify Conversion
fedex_df[['weight_(kilograms)', 'freight_cost_(usd)']].info()
print(fedex_df[['weight_(kilograms)', 'freight_cost_(usd)']].head())

#Handling Missing or Invalid Values
fedex_df['weight_(kilograms)'] = fedex_df['weight_(kilograms)'].fillna(fedex_df['weight_(kilograms)'].median())
fedex_df['freight_cost_(usd)'] = fedex_df['freight_cost_(usd)'].fillna(fedex_df['freight_cost_(usd)'].median())


#Freight Cost Per KG
fedex_df["freight_per_kg"] = fedex_df["freight_cost_(usd)"] / fedex_df["weight_(kilograms)"]

#Basic KPIs
print("Total Freight Cost:", fedex_df["freight_cost_(usd)"].sum())
print("Average Freight per KG:", fedex_df["freight_per_kg"].mean())





