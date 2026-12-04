import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import streamlit as st


st.set_page_config(page_title="Telecom Customer Churn Analysis", layout="wide")
st.title("Telecom Customer Churn Analysis")
st.caption("Explore customer churn patterns, tenure, charges, contracts and services.")

DATA_FILE = Path(__file__).parent / "Customer Churn.csv"


@st.cache_data
def load_and_clean_data(file):
    data = pd.read_csv(file)

    required_columns = ["TotalCharges", "SeniorCitizen", "Churn"]
    missing_columns = [col for col in required_columns if col not in data.columns]
    if missing_columns:
        raise ValueError(f"Dataset is missing required columns: {', '.join(missing_columns)}")

    data["TotalCharges"] = pd.to_numeric(
        data["TotalCharges"].replace(r"^\s*$", np.nan, regex=True),
        errors="coerce"
    )
    data["TotalCharges"] = data["TotalCharges"].fillna(0)
    data["SeniorCitizenType"] = data["SeniorCitizen"].map({0: "NO", 1: "Yes"}).fillna("Unknown")
    return data


uploaded_file = st.sidebar.file_uploader("Upload Customer Churn CSV", type=["csv"])

try:
    if uploaded_file is not None:
        df = load_and_clean_data(uploaded_file)
    elif DATA_FILE.exists():
        df = load_and_clean_data(DATA_FILE)
    else:
        st.info(
            "Upload your Customer Churn CSV using the sidebar, or add "
            "'Customer Churn.csv' to the same GitHub repository as this app."
        )
        st.stop()
except Exception as error:
    st.error(f"Could not load the dataset: {error}")
    st.stop()

st.sidebar.header("Filters")
churn_values = sorted(df["Churn"].dropna().unique().tolist())
selected_churn = st.sidebar.multiselect(
    "Filter by churn",
    options=churn_values,
    default=churn_values
)
filtered_df = df[df["Churn"].isin(selected_churn)] if selected_churn else df.iloc[0:0]

total_customers = len(df)
churned = int((df["Churn"] == "Yes").sum())
retained = int((df["Churn"] == "No").sum())
churn_rate = (churned / total_customers * 100) if total_customers else 0

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Customers", f"{total_customers:,}")
k2.metric("Churned Customers", f"{churned:,}")
k3.metric("Retained Customers", f"{retained:,}")
k4.metric("Churn Rate", f"{churn_rate:.1f}%")

with st.expander("Dataset preview and data quality"):
    st.write(f"**Dataset shape:** {df.shape[0]:,} rows × {df.shape[1]} columns")
    q1, q2 = st.columns(2)
    q1.metric("Duplicate rows", int(df.duplicated().sum()))
    q2.metric("Missing cells", int(df.isna().sum().sum()))
    st.dataframe(df.head(10), use_container_width=True)

st.divider()
st.subheader("1. Churn Distribution")
c1, c2, c3 = st.columns(3)

with c1:
    fig, ax = plt.subplots(figsize=(5, 4))
    df["Churn"].value_counts().plot(kind="bar", ax=ax)
    ax.set_title("Customer Churn Count")
    ax.set_xlabel("Churn")
    ax.set_ylabel("Customers")
    ax.tick_params(axis="x", rotation=0)
    st.pyplot(fig)
    plt.close(fig)

with c2:
    fig, ax = plt.subplots(figsize=(5, 4))
    df["Churn"].value_counts().plot(kind="pie", autopct="%1.1f%%", ax=ax)
    ax.set_title("Churn Percentage")
    ax.set_ylabel("")
    st.pyplot(fig)
    plt.close(fig)

with c3:
    fig, ax = plt.subplots(figsize=(5, 4))
    sns.countplot(data=df, x="Churn", ax=ax)
    ax.set_title("Churn Countplot")
    st.pyplot(fig)
    plt.close(fig)

st.divider()
st.subheader("2. Tenure and Total Charges")
n1, n2 = st.columns(2)

with n1:
    fig, ax = plt.subplots(figsize=(8, 4.5))
    sns.histplot(data=filtered_df, x="tenure", bins=30, hue="Churn", multiple="dodge", ax=ax)
    ax.set_title("Tenure Distribution by Churn")
    st.pyplot(fig)
    plt.close(fig)

with n2:
    fig, ax = plt.subplots(figsize=(8, 4.5))
    sns.kdeplot(data=filtered_df, x="TotalCharges", hue="Churn", ax=ax)
    ax.set_title("Total Charges Density by Churn")
    st.pyplot(fig)
    plt.close(fig)

st.divider()
st.subheader("3. Contract and Payment Method")
p1, p2 = st.columns(2)

with p1:
    if "Contract" in df.columns:
        fig, ax = plt.subplots(figsize=(8, 4.5))
        sns.countplot(data=filtered_df, x="Contract", hue="Churn", ax=ax)
        ax.set_title("Contract Type by Churn")
        ax.tick_params(axis="x", rotation=20)
        st.pyplot(fig)
        plt.close(fig)

with p2:
    if "PaymentMethod" in df.columns:
        fig, ax = plt.subplots(figsize=(8, 4.5))
        sns.countplot(data=filtered_df, x="PaymentMethod", hue="Churn", ax=ax)
        ax.set_title("Payment Method by Churn")
        ax.tick_params(axis="x", rotation=25)
        st.pyplot(fig)
        plt.close(fig)

st.divider()
st.subheader("4. Senior Citizen Type vs Churn")
ct = pd.crosstab(df["SeniorCitizenType"], df["Churn"], normalize="index") * 100
h1, h2 = st.columns([1, 2])

with h1:
    st.dataframe(ct.round(2), use_container_width=True)

with h2:
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.heatmap(ct, annot=True, fmt=".1f", cmap="YlGnBu", ax=ax)
    ax.set_title("Churn Percentage by Senior Citizen Type")
    st.pyplot(fig)
    plt.close(fig)

st.divider()
st.subheader("5. Categorical Features by Churn")
cat_cols = [
    "gender", "SeniorCitizen", "Partner", "Dependents", "PhoneService",
    "MultipleLines", "InternetService", "OnlineSecurity", "OnlineBackup",
    "DeviceProtection", "TechSupport", "StreamingTV", "StreamingMovies",
    "Contract", "PaperlessBilling", "PaymentMethod", "SeniorCitizenType"
]
available_cat_cols = [col for col in cat_cols if col in df.columns]

selected_cols = st.multiselect(
    "Select categorical columns",
    options=available_cat_cols,
    default=available_cat_cols
)

if selected_cols:
    n_cols = 3
    n_rows = math.ceil(len(selected_cols) / n_cols)
    fig, axes = plt.subplots(n_rows, n_cols, figsize=(18, n_rows * 4.5), squeeze=False)
    axes = axes.flatten()

    for idx, col in enumerate(selected_cols):
        ax = axes[idx]
        sns.countplot(data=filtered_df, x=col, hue="Churn", ax=ax)
        ax.set_title(f"{col} by Churn", fontsize=12, fontweight="bold")
        ax.set_xlabel("")
        ax.set_ylabel("Count")
        if df[col].nunique() > 4 or col in ["PaymentMethod", "InternetService"]:
            ax.tick_params(axis="x", rotation=35)
            for label in ax.get_xticklabels():
                label.set_ha("right")

    for idx in range(len(selected_cols), len(axes)):
        fig.delaxes(axes[idx])

    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

st.caption("Built with Streamlit, Pandas, NumPy, Matplotlib and Seaborn.")
