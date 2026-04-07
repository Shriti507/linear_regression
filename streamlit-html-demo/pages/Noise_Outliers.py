import streamlit as st
import matplotlib.pyplot as plt
from utils.data_utils import generate_data

st.title("⚠️ Noise & Outliers Effect")

noise = st.sidebar.slider("Noise",0.0,5.0,1.0)
outliers = st.sidebar.checkbox("Add Outliers")

X, y = generate_data(noise=noise,outliers=outliers)

fig, ax = plt.subplots()
ax.scatter(X,y)

st.pyplot(fig)

st.info("""
Outliers heavily influence linear regression
because squared error penalizes large mistakes.
""")