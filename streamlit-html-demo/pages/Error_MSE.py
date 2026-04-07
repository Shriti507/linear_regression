import streamlit as st
import matplotlib.pyplot as plt
from utils.data_utils import generate_data
from utils.model import mse

st.title("📉 Error Visualization (MSE)")

m = st.sidebar.slider("Slope", -5.0, 5.0, 1.0)
b = st.sidebar.slider("Intercept", -10.0, 10.0, 0.0)

X, y = generate_data()
y_pred = m * X + b

loss = mse(y, y_pred)

fig, ax = plt.subplots()
ax.scatter(X, y)

ax.plot(X, y_pred, color="red")

# residuals
for xi, yi, yp in zip(X, y, y_pred):
    ax.plot([xi, xi], [yi, yp], linestyle="dashed")

st.pyplot(fig)

st.metric("MSE", round(loss, 3))

st.info("Residual lines show prediction error.")