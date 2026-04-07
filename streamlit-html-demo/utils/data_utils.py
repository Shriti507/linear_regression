import numpy as np

def generate_data(n=50, noise=0.5, outliers=False):
    np.random.seed(42)

    X = np.linspace(0, 10, n)

    true_m = 2
    true_b = 1

    y = true_m * X + true_b

    # Gaussian noise
    y += np.random.normal(0, noise, size=n)

    # Inject outliers
    if outliers:
        idx = np.random.choice(n, 5)
        y[idx] += np.random.normal(15, 5, size=5)

    return X, y