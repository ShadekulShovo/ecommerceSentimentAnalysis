import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout='wide', page_title='E-commerce Survey Dashboard')

st.title('E-commerce Customer Survey Analytics Dashboard')

# Sidebar file uploader or hardcoded path
uploaded_file = st.sidebar.file_uploader("Upload dataset.csv", type=['csv'])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    # Fallback to local test path if run locally
    try:
        df = pd.read_csv('/content/drive/MyDrive/ecommerceData/dataset.csv')
    except Exception:
        st.warning("Please upload your survey dataset.csv file in the sidebar to start.")
        st.stop()

# Metrics KPI
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Reviews", len(df))
with col2:
    st.metric("Average Rating", round(df['Rating'].astype(float).mean(), 2) if 'Rating' in df.columns else "N/A")
with col3:
    st.metric("Unique Products", df['Product Name'].nunique() if 'Product Name' in df.columns else "N/A")

# Visualization 1: Sentiment Distribution by Category
st.subheader("Sentiment Count by Product Category")
if 'Product Category' in df.columns and 'Sentiment' in df.columns:
    fig1 = px.histogram(df, x='Product Category', color='Sentiment', barmode='group')
    st.plotly_chart(fig1, use_container_width=True)

# Visualization 2: Emotion Pie Chart
st.subheader("Emotion Distribution")
if 'Emotion' in df.columns:
    fig2 = px.pie(df, names='Emotion', hole=0.4)
    st.plotly_chart(fig2, use_container_width=True)
