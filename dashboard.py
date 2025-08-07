import streamlit as st
import pandas as pd
from scripts.data_loader import load_data
from scripts.visualizer import plot_top_companies, plot_layoffs_by_year, plot_industry_impact
from scripts.mongo_handler import save_to_mongo  # ✅ ENABLED

st.set_page_config(page_title="Global Tech Layoff Analyzer", layout="wide")
st.title("📉 Global Tech Layoff Analyzer")

# Load data
df = load_data("data/layoffs.csv")

# Sidebar filters
st.sidebar.header("Filters")
selected_year = st.sidebar.multiselect("Select Year", options=sorted(df['year'].unique()), default=df['year'].max())
filtered_df = df[df['year'].isin(selected_year)]

# MongoDB Save Button
if st.sidebar.button("💾 Save to MongoDB"):
    save_to_mongo(df, "mongodb://localhost:27017/", "layoffsDB", "layoffsData")
    st.sidebar.success("Data saved to MongoDB successfully!")

# Show DataFrame
with st.expander("📄 View Raw Data"):
    st.dataframe(filtered_df)

# Visualizations
st.subheader("Top Companies by Layoffs")
st.pyplot(plot_top_companies(filtered_df))

st.subheader("Layoffs Per Year")
st.pyplot(plot_layoffs_by_year(filtered_df))

st.subheader("Industries Most Affected")
st.pyplot(plot_industry_impact(filtered_df))
