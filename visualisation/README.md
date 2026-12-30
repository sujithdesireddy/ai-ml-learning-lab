# Data Visualisation

Use charts to explore patterns and communicate results honestly.

## Matplotlib basics
- Line charts for trends over ordered values.
- Bar charts for category comparisons.
- Histograms for distributions.
- Scatter plots for relationships between two numeric variables.
- Labels, titles, legends, and readable scales.

## Example
```python
import matplotlib.pyplot as plt

days = [1, 2, 3, 4, 5]
hours = [1.0, 1.5, 1.2, 2.0, 2.3]
plt.plot(days, hours, marker="o")
plt.xlabel("Day")
plt.ylabel("Study hours")
plt.title("Study time")
plt.show()
```

## Practice
Create a histogram, bar chart, and scatter plot from a small public or synthetic dataset. Write one sentence describing what each chart does and does not show.
