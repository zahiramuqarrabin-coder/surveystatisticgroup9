# survey_app.py
import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from io import StringIO

# -------------------------
# Language selection
# -------------------------
st.set_page_config(page_title="Survey Analysis WebApp", layout="wide")
lang = st.sidebar.selectbox("Select Language / Pilih Bahasa", ["English", "Indonesia"])

# -------------------------
# Language dictionary
# -------------------------
translations = {
    "English": {
        "title": "Survey Analysis WebApp",
        "upload": "Upload your survey CSV file",
        "descriptive": "Descriptive Analysis",
        "association": "Association Analysis",
        "select_column": "Select column for analysis",
        "correlation_matrix": "Correlation Matrix",
        "value_counts": "Value Counts / Frequency",
    },
    "Indonesia": {
        "title": "WebApp Analisis Survei",
        "upload": "Unggah file CSV survei Anda",
        "descriptive": "Analisis Deskriptif",
        "association": "Analisis Asosiasi",
        "select_column": "Pilih kolom untuk analisis",
        "correlation_matrix": "Matriks Korelasi",
        "value_counts": "Jumlah / Frekuensi",
    }
}

tr = translations[lang]

st.title(tr["title"])

# -------------------------
# Upload CSV
# -------------------------
uploaded_file = st.file_uploader(tr["upload"], type=["csv"])
if uploaded_file is not None:
    # Read CSV
    df = pd.read_csv(uploaded_file)
    
    st.subheader(tr["descriptive"])
    st.write("### Dataset Preview")
    st.dataframe(df.head())

    # Show summary statistics for numeric columns
    st.write("### Summary Statistics")
    st.write(df.describe())

    # Show value counts for categorical columns
    cat_cols = df.select_dtypes(include=['object']).columns.tolist()
    st.write("### Categorical Data Analysis")
    for col in cat_cols:
        st.write(f"**{col}**")
        st.write(df[col].value_counts())

    # -------------------------
    # Association Analysis
    # -------------------------
    st.subheader(tr["association"])
    # Select numeric columns
    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
    
    if len(numeric_cols) >= 2:
        st.write("### Correlation Matrix")
        corr = df[numeric_cols].corr()
        st.dataframe(corr)
        
        # Plot heatmap
        fig, ax = plt.subplots(figsize=(8,6))
        sns.heatmap(corr, annot=True, cmap='coolwarm', ax=ax)
        st.pyplot(fig)
    else:
        st.write("Not enough numeric columns for correlation analysis.")

    # Association between categorical variables (cross-tab)
    st.write("### Categorical Associations (Cross-tab)")
    if len(cat_cols) >= 2:
        col1 = st.selectbox(tr["select_column"], cat_cols, key="cat1")
        col2 = st.selectbox(tr["select_column"] + " 2", cat_cols, key="cat2")
        crosstab = pd.crosstab(df[col1], df[col2])
        st.write(crosstab)
        # Optional heatmap
        fig2, ax2 = plt.subplots(figsize=(8,6))
        sns.heatmap(crosstab, annot=True, cmap='viridis', ax=ax2)
        st.pyplot(fig2)
