import streamlit as st
import matplotlib.pyplot as plt
from utils.data_utils import generate_data
from utils.model import gradient_descent

st.title("⚡ Learning Rate Comparison")

X, y = generate_data()

rates = [0.001, 0.01, 0.1]

fig, ax = plt.subplots()

for lr in rates:
    history = gradient_descent(X,y,lr,60)
    losses = [h[2] for h in history]
    ax.plot(losses, label=f"lr={lr}")

ax.legend()
st.pyplot(fig)

st.info("""
Small LR → slow learning  
Optimal LR → smooth convergence  
Large LR → unstable
""")