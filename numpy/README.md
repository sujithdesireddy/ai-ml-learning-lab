# NumPy — Numerical Computing

## Core ideas
- `ndarray`, dimensions, shape, dtype.
- Creating arrays with `array`, `zeros`, `ones`, `arange`, and `linspace`.
- Indexing, slicing, boolean masks.
- Reshaping and combining arrays.
- Broadcasting and vectorised operations.
- Aggregations such as `sum`, `mean`, `min`, and `max`.

## Example
```python
import numpy as np

values = np.array([10, 20, 30, 40])
normalised = values / values.max()
print(values.shape)
print(normalised)
```

## Practice
1. Create a 1D and 2D array.
2. Select values using a boolean condition.
3. Calculate row and column means.
4. Compare a Python loop with a vectorised operation.
