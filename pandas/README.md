# Pandas — Data Analysis

## Core ideas
- Series and DataFrame.
- Load CSV files with `read_csv`.
- Inspect with `head`, `info`, `describe`, and `shape`.
- Select columns and filter rows.
- Handle missing values and duplicates.
- Group, aggregate, sort, and merge data.
- Export cleaned data with `to_csv`.

## Example
```python
import pandas as pd

data = pd.DataFrame({
    "subject": ["Python", "Maths", "Python"],
    "score": [85, 78, 92],
})
print(data.groupby("subject")["score"].mean())
```

## Practice
1. Load a permitted CSV dataset.
2. Inspect column types and missing values.
3. Group by one category and calculate an average.
4. Write a short summary of data quality issues.
