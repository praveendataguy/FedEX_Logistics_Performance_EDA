# FedEx Logistics Performance Analysis

A Python-based Exploratory Data Analysis (EDA) pipeline built to inspect, audit, and visualize supply chain operations data from the SCMS Delivery History dataset.

---

## 🛠 Tech Stack
* **Language:** Python
* **Data Manipulation:** pandas, numpy
* **Data Visualization:** matplotlib, seaborn

---

## 📁 Repository Structure & Script Overview

### `logistics-performance-analysis.py`
This script executes the initial dataset loading and diagnostic exploratory checks:

1. **Environment Configuration:** Sets pandas options (`display.max_columns`) to prevent terminal output truncation.
2. **Data Ingestion:** Loads `SCMS_Delivery_History_Dataset.csv` from the local `data/` directory.
3. **Structural Diagnostics:**
   * Prints full dataset dimension shapes (`.shape`).
   * Displays first 10 rows (`.head(10)`).
   * Generates dataset type and memory profiles (`.info()`).
   * Audits unique values across every column (`.nunique()`).
4. **Data Quality & Null Auditing:**
   * Computes duplicate row counts (`.duplicated().sum()`).
   * Summarizes raw missing value counts across all fields (`.isnull().sum()`).
   * Computes column-wise missing value percentages and renders a sorted bar plot visualization using `matplotlib`.
5. **Statistical Baseline:** Outputs descriptive statistical summaries (`.describe(include='all')`) across numeric and categorical variables.

