import streamlit as st

st.set_page_config(layout="wide")

st.title("📈 Linear Regression Learning Visualizer")

st.markdown("""
This interactive app explains **how Linear Regression learns**.

Navigate using the sidebar:

1️⃣ Data & Line Fit  
2️⃣ Error (MSE)  
3️⃣ Loss Surface  
4️⃣ Gradient Descent  
5️⃣ Learning Rate Experiments  
6️⃣ Noise & Outliers
""")

st.info("Goal: Understand how a model finds the best fitting line.")