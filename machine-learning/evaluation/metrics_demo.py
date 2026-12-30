"""Basic classification metric demonstration.

Requires: pip install scikit-learn
"""

from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def main():
    actual = [0, 1, 1, 0, 1, 0, 1, 1]
    predicted = [0, 1, 0, 0, 1, 0, 1, 1]

    print("Accuracy:", accuracy_score(actual, predicted))
    print("Confusion matrix:")
    print(confusion_matrix(actual, predicted))
    print("Report:")
    print(classification_report(actual, predicted, zero_division=0))


if __name__ == "__main__":
    main()
