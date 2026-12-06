# Task 01: E-Commerce Customer Churn — Data Analysis & Visualization

**Internship Program:** Devixo Solutions — AI/ML Internship Program  
**Author:** Muhammad Waleed  

## Project Objective
Perform an end-to-end Exploratory Data Analysis (EDA), data cleaning, statistical evaluation, data visualization, and interactive dashboard deployment on a real-world E-Commerce Customer Churn dataset to identify key drivers of customer attrition.

## Dataset Overview
* **Source:** Kaggle (E-Commerce Customer Churn Dataset)
* **Raw Size:** 3,941 rows × 11 columns
* **Cleaned Size:** 3,268 unique customer records × 11 features (removed 673 duplicate rows and imputed missing values using the median)

## Technologies & Libraries Used
* **Language:** Python 3.x
* **Tools:** VS Code, Jupyter Notebook, Streamlit
* **Libraries:** `pandas`, `numpy`, `matplotlib`, `seaborn`, `streamlit`

## Folder Structure
* `app/app.py` — Interactive Streamlit dashboard connected to `cleaned_dataset.csv`
* `dataset/` — Raw (`dataset.csv`) and cleaned (`cleaned_dataset.csv`) datasets
* `images/` — All 10 saved visualizations (300 DPI) and dashboard screenshots
* `notebook/Task_01_Data_Analysis.ipynb` — Complete 6-part Python analysis notebook
* `report/` — Final 20-section PDF project report
* `requirements.txt` — Required Python packages

## Key Findings
* **16.3% Overall Churn Rate** across 3,268 unique customers, with a **28.1% complaint rate**.
* **Early Tenure Risk (`r = -0.34`):** Churn is highest (>45%) in the first 0–2 months and drops to 0% after 21 months.
* **Complaints Trigger Churn (`r = +0.26`):** Customers who file complaints leave at a significantly higher rate.
* **Cashback Retention (`r = +0.46`):** Longer tenure strongly correlates with higher `CashbackAmount` (`250–325`).

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt