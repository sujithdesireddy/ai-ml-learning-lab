"""Starter NumPy array examples. Requires: pip install numpy"""

import numpy as np


def main():
    scores = np.array([72, 85, 91, 68, 88])
    print("Scores:", scores)
    print("Shape:", scores.shape)
    print("Mean:", scores.mean())
    print("Above 80:", scores[scores > 80])
    print("Normalised to 0–1:", scores / 100)


if __name__ == "__main__":
    main()
