"""Module 1: Basic dataset understanding."""
import pandas as pd

def describe_data(data):
    """Return row count, column count, and a data-type table."""
    types = []
    for column in data.columns:
        if column == "year":
            kind = "Time variable (year)"
        elif pd.api.types.is_numeric_dtype(data[column]):
            kind = "Numerical"
        else:
            kind = "Categorical"
        types.append({"Variable": column, "Type": kind,
                      "Missing values": int(data[column].isna().sum())})
    return {"observations": len(data), "variables": len(data.columns),
            "types": pd.DataFrame(types), "preview": data.head(10)}
