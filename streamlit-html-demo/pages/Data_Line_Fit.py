import streamlit as st
import matplotlib.pyplot as plt
from utils.data_utils import generate_data

st.title("📊 Data Distribution & Line Fitting")

# Sidebar
m = st.sidebar.slider("Slope (m)", -5.0, 5.0, 1.0)
b = st.sidebar.slider("Intercept (b)", -10.0, 10.0, 0.0)
noise = st.sidebar.slider("Noise", 0.0, 5.0, 0.5)

X, y = generate_data(noise=noise)

y_pred = m * X + b

fig, ax = plt.subplots()
ax.scatter(X, y, label="Data")
ax.plot(X, y_pred, color="red", label="Model Line")

ax.legend()
st.pyplot(fig)

st.info("""
Move slope and intercept sliders.
Observe how the line changes fit quality.
""")