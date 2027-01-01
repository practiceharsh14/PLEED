"""GDP-per-capita comparison functions using only the supplied WDI workbook."""
import pandas as pd


def rank_gdp_per_capita(data, year):
    """Return countries ranked by GDP per capita for one year (highest first)."""
    selected = data.loc[data["year"] == year, ["country", "country_code", "year", "gdp_per_capita"]].copy()
    selected = selected.dropna(subset=["gdp_per_capita"])
    selected = selected.sort_values("gdp_per_capita", ascending=False).reset_index(drop=True)
    selected["rank"] = range(1, len(selected) + 1)
    selected["gdp_per_capita"] = selected["gdp_per_capita"].astype(float)
    return selected[["rank", "country", "country_code", "year", "gdp_per_capita"]]


def compare_india_to_all(ranking):
    """Summarize India's rank and compare its value with the all-country median."""
    india_rows = ranking.loc[ranking["country"].str.casefold() == "india"]
    if india_rows.empty:
        return None
    india = india_rows.iloc[0]
    median_value = ranking["gdp_per_capita"].median()
    return {
        "rank": int(india["rank"]),
        "countries_counted": int(len(ranking)),
        "gdp_per_capita": float(india["gdp_per_capita"]),
        "median_gdp_per_capita": float(median_value),
        "difference_from_median": float(india["gdp_per_capita"] - median_value),
        "percentile_position": float((1 - (india["rank"] - 1) / max(len(ranking), 1)) * 100),
    }


def get_country_trends(data, countries):
    """Return selected countries' annual GDP-per-capita values for line charts."""
    return data.loc[data["country"].isin(countries), ["country", "year", "gdp_per_capita"]].dropna()
