"""Module 8: Generate short, data-supported insights."""
def generate_insights(snapshot, scorecard):
    insights = []
    valid = snapshot.dropna(subset=["life_expectancy", "gdp_per_capita"])
    if len(valid) > 2:
        corr = valid[["life_expectancy", "gdp_per_capita"]].corr().iloc[0, 1]
        insights.append(f"GDP per capita and life expectancy correlation: {corr:.2f}. This is an association, not proof of cause.")
    if not snapshot["life_expectancy"].dropna().empty:
        high = snapshot.loc[snapshot["life_expectancy"].idxmax()]
        low = snapshot.loc[snapshot["life_expectancy"].idxmin()]
        insights.append(f"Life expectancy spans {low['life_expectancy']:.1f} years in {low['country']} to {high['life_expectancy']:.1f} years in {high['country']}.")
    if not scorecard.empty:
        insights.append(f"The exploratory scorecard leader for this year is {scorecard.iloc[0]['country']}.")
    insights.append("The workbook contains total population, life expectancy and GDP per capita only. Population age structure and dependency ratios are not included.")
    insights.append("GDP per capita is measured in current US dollars, so inflation and exchange-rate changes affect year-to-year comparisons.")
    return insights
