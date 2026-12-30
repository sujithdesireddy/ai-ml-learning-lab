"""First regression workflow using a generated synthetic dataset.

Requires: pip install scikit-learn
"""

from sklearn.datasets import make_regression
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split


def main():
    features, target = make_regression(
        n_samples=200,
        n_features=1,
        noise=15,
        random_state=42,
    )
    x_train, x_test, y_train, y_test = train_test_split(
        features,
        target,
        test_size=0.2,
        random_state=42,
    )

    model = LinearRegression()
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)

    print("MAE:", round(mean_absolute_error(y_test, predictions), 2))
    print("R²:", round(r2_score(y_test, predictions), 3))
    print("Note: this is a synthetic teaching example, not a real-world model.")


if __name__ == "__main__":
    main()
