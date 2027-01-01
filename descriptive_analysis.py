"""Module 2: Descriptive statistics."""
import pandas as pd

def analyze_column(values):
    """Return mean, median, variance, standard deviation, quartiles and IQR outliers."""
    values = pd.to_numeric(values, errors="coerce").dropna()
    if values.empty:
        return {"Count": 0}
    q1 = values.quantile(0.25)
    q3 = values.quantile(0.75)
    iqr = q3 - q1
    return {
        "Count": int(values.count()),
        "Mean": values.mean(),
        "Median": values.median(),
        "Variance": values.var(),
        "Standard deviation": values.std(),
        "Minimum": values.min(),
        "Q1": q1,
        "Q3": q3,
        "Maximum": values.max(),
        "IQR": iqr,
        "Outlier count": int(((values < q1 - 1.5 * iqr) | (values > q3 + 1.5 * iqr)).sum()),
    }

def make_summary_table(data, columns):
    """Run descriptive analysis for each selected column."""
    rows = []
    for column in columns:
        row = analyze_column(data[column])
        row["Variable"] = column
        rows.append(row)
    return pd.DataFrame(rows).set_index("Variable")
