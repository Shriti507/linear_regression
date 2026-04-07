import streamlit as st
import matplotlib.pyplot as plt
from utils.data_utils import generate_data
from utils.model import gradient_descent

st.title("🚶 Gradient Descent Learning")

lr = st.sidebar.slider("Learning Rate",0.001,0.1,0.01)
epochs = st.sidebar.slider("Epochs",10,200,50)

X, y = generate_data()

history = gradient_descent(X,y,lr,epochs)

losses = [h[2] for h in history]

fig, ax = plt.subplots()
ax.plot(losses)

ax.set_xlabel("Iterations")
ax.set_ylabel("Loss")

st.pyplot(fig)

st.info("Loss decreases as model learns.")