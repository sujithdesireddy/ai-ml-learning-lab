"""Starter Pandas DataFrame example. Requires: pip install pandas"""

import pandas as pd


def main():
    students = pd.DataFrame({
        "student": ["Asha", "Ravi", "Mina", "Dev"],
        "subject": ["Python", "Python", "Maths", "Maths"],
        "score": [86, 74, 91, 79],
    })

    print("Preview:")
    print(students.head())
    print("\nSummary:")
    print(students["score"].describe())
    print("\nAverage by subject:")
    print(students.groupby("subject")["score"].mean())


if __name__ == "__main__":
    main()
