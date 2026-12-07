"""Optional web dashboard.  Run: streamlit run app.py"""
import streamlit as st
import pandas as pd
from src.profiler import profile
from src.cleaner import clean
from src.anomaly import detect_anomalies

st.set_page_config(page_title="AI Data Management", layout="wide")
st.title("AI-Based Data Management")

file = st.file_uploader("Upload a CSV file", type=["csv"])
contamination = st.sidebar.slider("Anomaly sensitivity", 0.01, 0.20, 0.05, 0.01)

if file:
    raw = pd.read_csv(file)
    st.subheader("Raw data")
    st.dataframe(raw.head(50))
    p = profile(raw)
    c1, c2, c3 = st.columns(3)
    c1.metric("Rows", p["rows"]); c2.metric("Duplicates", p["duplicate_rows"])
    c3.metric("Columns with missing values", len(p["missing_values"]))

    result = detect_anomalies(clean(raw), contamination)
    st.subheader("Cleaned data with anomaly flags")
    st.dataframe(result)
    st.write(f"Anomalies found: **{int(result['is_anomaly'].sum())}**")
    st.download_button("Download cleaned CSV", result.to_csv(index=False), "cleaned_data.csv")
