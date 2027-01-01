"""Module 3: Create the Global Development Scorecard."""
import numpy as np
import pandas as pd

def min_max_score(values):
    """Scale values between 0 and 100."""
    values = pd.to_numeric(values, errors="coerce")
    low, high = values.min(), values.max()
    if pd.isna(low) or pd.isna(high) or high == low:
        return pd.Series(50.0, index=values.index)
    return (values - low) / (high - low) * 100

def build_scorecard(snapshot):
    """Rank countries using life expectancy, log GDP per capita, and population growth moderation.

    This is an exploratory class project index, not an official development ranking.
    Population score rewards growth closer to the selected-year median growth rate.
    """
    result = snapshot.copy()
    result = result.dropna(subset=["population", "life_expectancy", "gdp_per_capita"])
    result = result[(result["population"] > 0) & (result["gdp_per_capita"] > 0)]
    if result.empty:
        return result
    result["life_score"] = min_max_score(result["life_expectancy"])
    result["economic_score"] = min_max_score(np.log1p(result["gdp_per_capita"]))
    growth = result["population_growth_pct"].fillna(result["population_growth_pct"].median())
    median_growth = growth.median()
    distance = (growth - median_growth).abs()
    result["population_score"] = 100 - min_max_score(distance)
    result["development_health_index"] = (
        0.40 * result["life_score"] +
        0.40 * result["economic_score"] +
        0.20 * result["population_score"]
    )
    result["rank"] = result["development_health_index"].rank(ascending=False, method="min").astype(int)
    return result.sort_values("rank")
