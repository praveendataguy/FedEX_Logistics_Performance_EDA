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


