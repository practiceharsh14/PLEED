"""Create a simple report text file."""
from pathlib import Path
from descriptive_analysis import make_summary_table
from insights import generate_insights
from gdp_comparison import rank_gdp_per_capita, compare_india_to_all

def create_report(snapshot, scorecard, year):
    """Save selected-year summary, scorecard top countries, insights and limitations."""
    Path("output").mkdir(exist_ok=True)
    file_path = Path("output") / f"ames_report_{year}.txt"
    columns = [c for c in ["population", "population_growth_pct", "life_expectancy", "gdp_per_capita"] if c in snapshot.columns]
    with file_path.open("w", encoding="utf-8") as file:
        file.write("GLOBAL DEVELOPMENT SCORECARD\n")
        file.write("Population, Life Expectancy and Economic Development\n")
        file.write("Source: supplied World Bank WDI Excel workbook\n")
        file.write(f"Selected year: {year}\n\n")
        file.write("DESCRIPTIVE STATISTICS\n")
        file.write(make_summary_table(snapshot, columns).round(3).to_string())
        file.write("\n\nTOP 10 SCORECARD COUNTRIES\n")
        if not scorecard.empty:
            file.write(scorecard[["rank", "country", "development_health_index"]].head(10).round(2).to_string(index=False))
        file.write("\n\nINDIA GDP-PER-CAPITA COMPARISON\n")
        ranking = rank_gdp_per_capita(snapshot, year)
        india = compare_india_to_all(ranking)
        if india:
            file.write(f"Year: {year}\n")
            file.write(f"India rank: {india['rank']} of {india['countries_counted']} countries/economies with data\n")
            file.write(f"India GDP per capita (current US$): {india['gdp_per_capita']:.2f}\n")
            file.write(f"All-country median GDP per capita (current US$): {india['median_gdp_per_capita']:.2f}\n")
            file.write("This is a descriptive ranking using current US dollars, not total GDP or an official development classification.\n")
        else:
            file.write("India has no GDP-per-capita value for this selected year.\n")
        file.write("\n\nINSIGHTS\n")
        for item in generate_insights(snapshot, scorecard):
            file.write("- " + item + "\n")
        file.write("\nScore index is an exploratory classroom measure, not an official ranking. Population score rewards growth closer to the selected-year median; this assumption is debatable and should be discussed.\n")
        file.write("Statistical tests use country-level observations and may violate independence assumptions.\n")
    return str(file_path)
