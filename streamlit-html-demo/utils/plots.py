import matplotlib.pyplot as plt
import plotly.graph_objects as go
import numpy as np


def plot_line_fit(X, y, y_pred):
    fig, ax = plt.subplots()

    ax.scatter(X, y, label="Data")
    ax.plot(X, y_pred, color="red", label="Model Line")

    ax.set_xlabel("X")
    ax.set_ylabel("y")
    ax.legend()

    return fig

