# Customer Churn Data Analysis Dashboard

An interactive **Streamlit** dashboard built to explore and visualize customer attrition patterns across a telecom dataset of **7,043 customers** and **22 features**[cite: 1, 2].

---

## 📊 Key Dataset Metrics

| Metric | Value |
| :--- | :--- |
| **Total Customers** | 7,043 |
| **Retained Customers (`No`)** | 5,174 (73.5%) |
| **Churned Customers (`Yes`)** | 1,869 (26.5%) |
| **Missing / Duplicate Records** | 0[cite: 1, 2] |

---

## 🔍 Key Analytical Insights

* **Contract Type:** Customers on **Month-to-month** contracts show the highest churn volume by a wide margin, whereas **One year** and **Two year** contracts retain customers far more effectively.
* **Senior Citizens:** Senior citizens (`SeniorCitizenType = Yes`) experience a **41.68%** churn rate compared to **23.61%** among non-senior customers.
* **Tenure & Total Charges:** Churn is heavily concentrated among new customers in their **first few months of tenure** and at lower `TotalCharges` levels, while long-tenure customers rarely churn.
* **Internet & Add-on Services:** **Fiber optic** internet subscribers and customers without **OnlineSecurity**, **TechSupport**, or **OnlineBackup** exhibit noticeably higher churn counts.
* **Billing & Payment Method:** Customers using **Electronic check** and **PaperlessBilling** account for the largest share of churn among billing categories[cite: 1, 3, 5].

---

## 🖥️ Dashboard Sections

1. **Sidebar Controls & KPI Cards:** Upload a custom `Customer Churn.csv` file, filter numeric distributions by `Churn` status (`Yes` / `No`), inspect top-level KPI metrics, and expand a preview table of the cleaned dataset[cite: 1, 2].
2. **Churn Distribution:** Compare overall retention vs. churn using a bar chart, percentage share pie chart, and Seaborn countplot[cite: 1, 2].
3. **Tenure & Total Charges Analysis:** Examine customer tenure histograms (`bins=70`) and `TotalCharges` kernel density estimates (KDE) split by churn status[cite: 1, 3].
4. **SeniorCitizenType vs. Churn Heatmap:** View a row-normalized percentage crosstab table alongside an annotated Seaborn heatmap[cite: 1, 3].
5. **Categorical Countplot Matrix:** Dynamically select from **17 categorical columns** (`gender`, `SeniorCitizen`, `Partner`, `Dependents`, `PhoneService`, `MultipleLines`, `InternetService`, `OnlineSecurity`, `OnlineBackup`, `DeviceProtection`, `TechSupport`, `StreamingTV`, `StreamingMovies`, `Contract`, `PaperlessBilling`, `PaymentMethod`, and `SeniorCitizenType`) rendered in a 3-column subplot grid with `hue="Churn"`[cite: 1, 4, 5].

---
## 🚀 Live Dashboard

Explore the interactive Telecom Customer Churn Analysis Dashboard:

👉 **[Click here to view the Live Streamlit App](https://telecom-customer-churn-eda-khlv4vrtmluhjt2aom89ih.streamlit.app/)**



## 🗂️ Repository Structure

```text
customer-churn-analysis-dashboard/
├── app.py                  # Main Streamlit dashboard application
├── Customer Churn.csv      # Telecom customer churn dataset (7,043 rows
