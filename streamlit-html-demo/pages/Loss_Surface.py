import streamlit as st
import numpy as np
import plotly.graph_objects as go
from utils.data_utils import generate_data
from utils.model import mse

st.title("🌄 Loss Surface")

X, y = generate_data()

m_vals = np.linspace(-3,5,40)
b_vals = np.linspace(-5,5,40)

Z = np.zeros((40,40))

for i,m in enumerate(m_vals):
    for j,b in enumerate(b_vals):
        Z[i,j] = mse(y, m*X+b)

fig = go.Figure(data=
    go.Contour(
        x=b_vals,
        y=m_vals,
        z=Z
    )
)

st.plotly_chart(fig)

st.info("Each point represents error for a parameter pair (m,b).")