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

#### Data Cleaning & Wrangling
* **Column Standardization:** Converts all column headers to `snake_case` (lowercase with spaces replaced by underscores).
* **Datetime Conversion:** Parses all date attributes (`po_sent_to_vendor_date`, `delivered_to_client_date`, etc.) using flexible mixed-format conversion.
* **Numeric Cleaning:** Extracts clean numeric floats from string fields containing special characters (`$`, commas, non-digit artifacts) for fields like `weight_(kilograms)` and `freight_cost_(usd)`.
* **Missing Value Imputation:** Imputes missing weight and freight cost entries using median values to preserve distribution integrity.

#### Feature Engineering & KPIs
* **`lead_time`:** Calculates order duration in days between purchase order dispatch and client receipt.
* **`on_time`:** Generates a binary flag (`1` / `0`) by comparing actual delivery dates against scheduled delivery targets.
* **`freight_per_kg`:** Derives unit freight cost ($/kg) by dividing total freight cost by shipment weight.
* **KPI Metrics Generated:** Computes overall shipment volume, average lead time, on-time delivery rate, total freight expenditure, and average freight cost per kilogram.

#### Data Visualization & Relationship Analysis
* **Operational Distributions:** Analyzes `lead_time` and `freight_cost_(usd)` spread using histograms layered with Kernel Density Estimates (KDE).
* **Geographical Spend Analysis:** Aggregates and ranks the top 10 destination countries by total shipping expenditure.
* **Fulfillment Diagnostics:** Uses box plots to evaluate lead time variance across different shipment modes (Air, Truck, Ocean).
* **Temporal Performance:** Resamples data monthly to trace historical on-time delivery rate trends over time.
* **Feature Correlation:** Generates a correlation heatmap across key numerical variables (`lead_time`, `line_item_value`, `freight_cost_(usd)`, `weight_(kilograms)`, `freight_per_kg`) to isolate linear dependencies.

---

## 🚀 How to Run

1. **Environment Setup:**
   ```bash
   pip install numpy pandas matplotlib seaborn