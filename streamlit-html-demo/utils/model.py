import numpy as np

# Mean Squared Error
def mse(y, y_pred):
    return np.mean((y - y_pred) ** 2)


# Gradient Descent
def gradient_descent(X, y, lr=0.01, epochs=50):

    m, b = 0, 0
    n = len(X)

    history = []

    for _ in range(epochs):
        y_pred = m * X + b

        dm = (-2/n) * np.sum(X * (y - y_pred))
        db = (-2/n) * np.sum(y - y_pred)

        m -= lr * dm
        b -= lr * db

        loss = mse(y, y_pred)
        history.append((m, b, loss))

    return history