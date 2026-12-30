"""Create a basic chart from synthetic data. Requires: pip install matplotlib"""

import matplotlib.pyplot as plt


def main():
    days = [1, 2, 3, 4, 5, 6, 7]
    study_hours = [1.0, 1.5, 1.2, 2.0, 1.8, 2.3, 2.1]

    plt.plot(days, study_hours, marker="o")
    plt.xlabel("Day")
    plt.ylabel("Study hours")
    plt.title("Example weekly study hours (synthetic data)")
    plt.grid(True)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
