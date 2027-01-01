"""Load and prepare the Excel dataset supplied with the project."""
import pandas as pd
from pathlib import Path

DATA_FILE = Path("data") / "P_Data_Extract_From_World_Development_Indicators.xlsx"

SERIES_MAP = {
    "SP.POP.TOTL": "population",
    "SP.DYN.LE00.IN": "life_expectancy",
    "NY.GDP.PCAP.CD": "gdp_per_capita",
}

def load_wdi_data(file_path=DATA_FILE):
    """Read the provided WDI Excel file and return one row per country and year."""
    raw = pd.read_excel(file_path, sheet_name="Data")
    year_columns = [column for column in raw.columns if "[YR" in str(column)]
    raw = raw[raw["Series Code"].isin(SERIES_MAP)].copy()
    raw = raw.rename(columns={"Country Name": "country", "Country Code": "country_code",
                              "Series Code": "series_code", "Series Name": "series_name"})
    long_data = raw.melt(
        id_vars=["country", "country_code", "series_code", "series_name"],
        value_vars=year_columns, var_name="year_label", value_name="value"
    )
    long_data["year"] = long_data["year_label"].str.extract(r"(\d{4})").astype(int)
    long_data["value"] = pd.to_numeric(long_data["value"], errors="coerce")
    long_data = long_data.drop(columns=["year_label"])
    wide_data = long_data.pivot_table(
        index=["country", "country_code", "year"],
        columns="series_code", values="value", aggfunc="first"
    ).reset_index()
    wide_data = wide_data.rename(columns=SERIES_MAP)
    for column in ["population", "life_expectancy", "gdp_per_capita"]:
        if column not in wide_data.columns:
            wide_data[column] = pd.NA
    wide_data["population_growth_pct"] = (
        wide_data.sort_values(["country", "year"])
        .groupby("country")["population"].pct_change() * 100
    )
    return wide_data.sort_values(["country", "year"]).reset_index(drop=True)

def get_source_metadata(file_path=DATA_FILE):
    """Read indicator names and descriptions from the workbook metadata sheet."""
    try:
        metadata = pd.read_excel(file_path, sheet_name="Series - Metadata")
        return metadata[["Code", "Indicator Name", "Unit of measure", "Source"]]
    except Exception:
        return pd.DataFrame()
