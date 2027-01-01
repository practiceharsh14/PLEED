"""Main dashboard: imports functions from the project's own modules."""
import streamlit as st
import pandas as pd
import numpy as np

from data_loader import load_wdi_data
from data_understanding import describe_data
from descriptive_analysis import make_summary_table
from scorecard import build_scorecard
from visualizations import histogram, boxplot, bar_chart, line_chart, scatter_chart, heatmap
from probability_analysis import add_events, probability, conditional_probability, bayes_probability
from inferential_statistics import (mean_confidence_interval, one_sample_t_test,
    chi_square_test, one_way_anova, proportion_confidence_interval, one_sample_z_test)
from linear_algebra import prepare_matrix, mean_center, run_pca
from insights import generate_insights
from report import create_report
from gdp_comparison import rank_gdp_per_capita, compare_india_to_all, get_country_trends

st.set_page_config(page_title="Global Development Scorecard", layout="wide")

# Orange + blue dashboard theme: styling only; analysis and dataset calculations are unchanged.
st.markdown("""
<style>
:root {
    --brand-blue: #123B66;
    --brand-blue-light: #EAF3FB;
    --brand-orange: #F28C28;
    --brand-orange-dark: #D96B0B;
}

/* Main page and readable default text */
.stApp {
    background: linear-gradient(135deg, #F7FAFD 0%, #FFFFFF 58%, #FFF8F1 100%);
    color: #263746;
}
[data-testid="stHeader"] {
    background: rgba(255, 255, 255, 0.96);
}
[data-testid="stMain"] p,
[data-testid="stMain"] label,
[data-testid="stMain"] li,
[data-testid="stMain"] [data-testid="stCaptionContainer"] {
    color: #263746;
}
h1, h2, h3, h4, h5, h6,
[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3 {
    color: #123B66 !important;
}
[data-testid="stCaptionContainer"] {
    color: #526579 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #123B66 0%, #1B568A 100%);
}
[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}
[data-testid="stSidebar"] [data-baseweb="select"] > div,
[data-testid="stSidebar"] [data-baseweb="input"] > div {
    background: #FFFFFF !important;
}
[data-testid="stSidebar"] [data-baseweb="select"] input,
[data-testid="stSidebar"] [data-baseweb="input"] input {
    color: #123B66 !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #D8E5F1;
    border-top: 4px solid #F28C28;
    padding: 14px 16px;
    border-radius: 12px;
    box-shadow: 0 3px 12px rgba(18, 59, 102, 0.06);
}
[data-testid="stMetricLabel"] {
    color: #315A7D !important;
}
[data-testid="stMetricValue"] {
    color: #123B66 !important;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    background: #F28C28;
    color: #FFFFFF;
    border: 1px solid #F28C28;
    border-radius: 8px;
    font-weight: 600;
}
.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #D96B0B;
    color: #FFFFFF;
    border-color: #D96B0B;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 6px;
}
.stTabs [data-baseweb="tab"] {
    background: #EAF3FB;
    border-radius: 8px 8px 0 0;
    color: #123B66 !important;
    padding: 8px 12px;
}
.stTabs [data-baseweb="tab"] p {
    color: #123B66 !important;
}
.stTabs [aria-selected="true"] {
    background: #F28C28 !important;
    color: #FFFFFF !important;
}
.stTabs [aria-selected="true"] p {
    color: #FFFFFF !important;
}

/* Tables, alerts and separators */
[data-testid="stDataFrame"] {
    border: 1px solid #D8E5F1;
    border-radius: 8px;
}
[data-testid="stAlert"] {
    border-radius: 10px;
}
hr {
    border-color: #D8E5F1;
}

/* Inputs on the main page */
[data-testid="stMain"] [data-baseweb="select"] input,
[data-testid="stMain"] [data-baseweb="input"] input {
    color: #263746 !important;
}
</style>
""", unsafe_allow_html=True)

st.title("Global Development Scorecard")
st.caption("Population • Life Expectancy • Economic Development | AMES + PDS mini-project")

@st.cache_data
def load_data():
    return load_wdi_data()

data = pd.DataFrame()

try:
    data = load_data()
except Exception as error:
    st.error("Could not read the supplied Excel dataset. Ensure the data file remains in the data folder.")
    st.code(str(error))
    st.stop()

years = sorted(data["year"].dropna().unique().tolist())
with st.sidebar:
    st.header("Dashboard controls")
    year = st.select_slider("Select year", options=years, value=years[-1])
    countries = sorted(data["country"].dropna().unique())
    selected_countries = st.multiselect("Countries for trend chart", countries,
        default=[c for c in ["India", "China", "United States", "Brazil"] if c in countries])
    st.caption("All charts use the supplied Excel workbook. No live download is required.")

snapshot = data[data["year"] == year].copy()
trend = data[data["country"].isin(selected_countries)].copy()
scorecard = build_scorecard(snapshot)

m1, m2, m3, m4 = st.columns(4)
m1.metric("Countries in selected year", f"{snapshot['country'].nunique():,}")
m2.metric("Life expectancy records", f"{snapshot['life_expectancy'].notna().sum():,}")
m3.metric("GDP per capita records", f"{snapshot['gdp_per_capita'].notna().sum():,}")
m4.metric("Year", str(year))

tabs = st.tabs(["Project & Data", "Scorecard", "Descriptive Statistics", "Visualizations",
                "Probability", "Inferential Statistics", "Linear Algebra & PCA", "Insights & Report",
                "India GDP Comparison"])

with tabs[0]:
    st.header("1. Data Understanding")
    summary = describe_data(data)
    a, b = st.columns(2)
    a.metric("Observations (country-years)", f"{summary['observations']:,}")
    b.metric("Variables", summary["variables"])
    st.write("**Dataset type:** multivariate, annual country-level time-series data.")
    st.write("**Main variables:** population (discrete count), life expectancy (continuous, years), GDP per capita (continuous, current US$), derived population growth (%), country and year.")
    st.write("**Target/outcome variable for relationship analysis:** life expectancy. Economic indicator: GDP per capita.")
    st.subheader("Variable types and missing values")
    st.dataframe(summary["types"], use_container_width=True)
    st.subheader("Dataset preview")
    st.dataframe(data.head(12), use_container_width=True)
    st.write("**Source:** user-provided World Bank WDI extract, 2016–2023, with three indicators.")
    st.write("**Important scope note:** population growth is calculated from population totals. The workbook does not provide age structure, dependency ratios, income groups, or regional classifications.")

with tabs[1]:
    st.header("Global Development Scorecard")
    st.write("The index combines life expectancy (40%), log GDP per capita (40%), and a population-growth moderation score (20%). Scores are min-max scaled within the selected year.")
    st.warning("This is an exploratory classroom index, not an official World Bank ranking. A population growth rate near the sample median is treated as more moderate; that is an assumption, not a universal definition of development.")
    if not scorecard.empty:
        st.dataframe(scorecard[["rank", "country", "population", "population_growth_pct",
            "life_expectancy", "gdp_per_capita", "life_score", "economic_score",
            "population_score", "development_health_index"]].head(30).round(2),
            use_container_width=True)
        st.download_button("Download full scorecard CSV", scorecard.to_csv(index=False).encode("utf-8"),
                           f"scorecard_{year}.csv", "text/csv")
        st.plotly_chart(bar_chart(scorecard.head(15), "country", "development_health_index",
                                  "Top 15 Countries by Exploratory Development Health Index"),
                        use_container_width=True)

with tabs[2]:
    st.header("2. Descriptive Statistical Analysis")
    variables = ["population", "population_growth_pct", "life_expectancy", "gdp_per_capita"]
    chosen = st.multiselect("Choose variables", variables,
        default=["population_growth_pct", "life_expectancy", "gdp_per_capita"])
    if chosen:
        st.dataframe(make_summary_table(snapshot, chosen).round(3), use_container_width=True)
        st.caption("Outliers are flagged using Q1 − 1.5×IQR and Q3 + 1.5×IQR. Outliers may be real observations.")

with tabs[3]:
    st.header("3. Data Visualizations")
    left, right = st.columns(2)
    left.plotly_chart(histogram(snapshot, "population", "Population Distribution"), use_container_width=True)
    right.plotly_chart(histogram(snapshot, "population_growth_pct", "Derived Annual Population Growth (%)"), use_container_width=True)
    left, right = st.columns(2)
    left.plotly_chart(histogram(snapshot, "life_expectancy", "Life Expectancy Distribution"), use_container_width=True)
    right.plotly_chart(boxplot(snapshot, "life_expectancy", "Life Expectancy Boxplot and Outliers"), use_container_width=True)
    left, right = st.columns(2)
    left.plotly_chart(histogram(snapshot, "gdp_per_capita", "GDP per Capita Distribution"), use_container_width=True)
    right.plotly_chart(boxplot(snapshot, "gdp_per_capita", "GDP per Capita Boxplot"), use_container_width=True)
    st.plotly_chart(scatter_chart(snapshot, "gdp_per_capita", "life_expectancy",
                                  "GDP per Capita vs Life Expectancy", log_x=True), use_container_width=True)
    if not trend.empty:
        st.plotly_chart(line_chart(trend, "year", "population", "country",
                                   "Population Trends for Selected Countries"), use_container_width=True)
        st.plotly_chart(line_chart(trend, "year", "life_expectancy", "country",
                                   "Life Expectancy Trends for Selected Countries"), use_container_width=True)
        st.plotly_chart(line_chart(trend, "year", "gdp_per_capita", "country",
                                   "GDP per Capita Trends for Selected Countries"), use_container_width=True)
    corr = snapshot[["population", "population_growth_pct", "life_expectancy", "gdp_per_capita"]].corr()
    st.plotly_chart(heatmap(corr, "Correlation Heatmap"), use_container_width=True)
    st.plotly_chart(heatmap(snapshot[["population", "population_growth_pct", "life_expectancy", "gdp_per_capita"]].cov(),
                            "Covariance Heatmap"), use_container_width=True)
    st.write("Grouped/stacked bar charts are not forced here because the supplied workbook has no income-group or region category. Country rankings are shown as bar charts instead.")

with tabs[4]:
    st.header("4. Probability Analysis")
    events = add_events(snapshot.dropna(subset=["life_expectancy", "gdp_per_capita"]).copy())
    if len(events):
        p_high_life = probability(events["high_life"])
        p_high_gdp = probability(events["high_gdp"])
        p_life_given_gdp = conditional_probability(events["high_life"], events["high_gdp"])
        p_gdp_given_life = conditional_probability(events["high_gdp"], events["high_life"])
        not_gdp = ~events["high_gdp"]
        p_life_given_not_gdp = probability(events.loc[not_gdp, "high_life"]) if not_gdp.any() else np.nan
        bayes = bayes_probability(p_high_gdp, p_life_given_gdp, p_life_given_not_gdp)
        st.write(f"P(above-median life expectancy) = **{p_high_life:.3f}**")
        st.write(f"P(above-median GDP per capita) = **{p_high_gdp:.3f}**")
        st.write(f"P(above-median life expectancy | above-median GDP per capita) = **{p_life_given_gdp:.3f}**")
        st.write(f"Bayes: P(above-median GDP per capita | above-median life expectancy) = **{p_gdp_given_life:.3f}**")
        st.caption("Events are defined relative to the selected-year median. These are descriptive probabilities, not causal claims.")

with tabs[5]:
    st.header("5. Inferential Statistics")
    life = snapshot["life_expectancy"].dropna()
    if len(life) > 1:
        mean, low, high = mean_confidence_interval(life)
        st.write(f"95% confidence interval for mean life expectancy: **{low:.2f} to {high:.2f} years**.")
        reference = st.number_input("Reference mean for t-test (years)", min_value=0.0, max_value=120.0, value=70.0)
        t_stat, t_p = one_sample_t_test(life, reference)
        st.write(f"One-sample t-test: t = {t_stat:.3f}, p = {t_p:.4g}.")
        st.caption("This compares the selected-year country mean with the reference value. Countries are not a random sample, so interpret p-values cautiously.")
        known_sd = st.number_input("Known population SD for demonstration z-test (years)", min_value=0.1, value=10.0)
        z_stat, z_p = one_sample_z_test(life, reference, known_sd)
        st.write(f"Illustrative z-test: z = {z_stat:.3f}, p = {z_p:.4g}. The chosen SD is a teaching assumption, not known from the workbook.")
        high_growth = snapshot["population_growth_pct"].dropna() > 2
        prop, prop_low, prop_high = proportion_confidence_interval(int(high_growth.sum()), len(high_growth))
        st.write(f"95% approximate CI for proportion of countries with population growth above 2%: {prop_low:.3f} to {prop_high:.3f}.")
        test_data = snapshot.dropna(subset=["life_expectancy"]).copy()
        test_data["life_group"] = test_data["life_expectancy"] >= test_data["life_expectancy"].median()
        test_data["gdp_group"] = test_data["gdp_per_capita"] >= test_data["gdp_per_capita"].median()
        chi, chi_p, _ = chi_square_test(test_data.dropna(subset=["gdp_per_capita"]), "gdp_group", "life_group")
        st.write(f"Chi-square test (above-median GDP vs above-median life expectancy): χ² = {chi:.3f}, p = {chi_p:.4g}.")
        groups = [part["life_expectancy"].dropna() for _, part in snapshot.groupby(pd.cut(snapshot["gdp_per_capita"], 3))]
        f_stat, anova_p = one_way_anova(groups)
        st.write(f"One-way ANOVA (life expectancy across three GDP-per-capita bands): F = {f_stat:.3f}, p = {anova_p:.4g}.")
        st.caption("Statistical significance is not the same as practical importance. GDP bands are created from the selected year's data.")
    else:
        st.info("Not enough non-missing observations to run tests.")

with tabs[6]:
    st.header("6. Linear Algebra and PCA")
    columns = st.multiselect("Variables for matrix/PCA", ["population", "population_growth_pct", "life_expectancy", "gdp_per_capita"],
                             default=["population_growth_pct", "life_expectancy", "gdp_per_capita"])
    if len(columns) >= 2 and len(snapshot) > 3:
        matrix = prepare_matrix(snapshot, columns)
        centered = mean_center(matrix)
        st.write("Data matrix shape (countries × variables):", matrix.shape)
        st.write("Mean-centered matrix preview:")
        st.dataframe(centered.head(), use_container_width=True)
        st.plotly_chart(heatmap(matrix.corr(), "Correlation Matrix"), use_container_width=True)
        st.plotly_chart(heatmap(centered.cov(), "Covariance Matrix"), use_container_width=True)
        covariance, eigenvalues, eigenvectors, explained, scores, loadings = run_pca(matrix)
        st.bar_chart(pd.DataFrame({"Component": [f"PC{i+1}" for i in range(len(explained))],
                                   "Explained variance (%)": explained * 100}).set_index("Component"))
        st.write("Eigenvalues:", [round(float(value), 3) for value in eigenvalues])
        st.write("Eigenvectors / loadings:")
        st.dataframe(loadings.round(3), use_container_width=True)
        pca_frame = pd.DataFrame({"PC1": scores[:, 0], "PC2": scores[:, 1], "country": snapshot["country"].values})
        st.plotly_chart(__import__("plotly.express", fromlist=["scatter"]).scatter(
            pca_frame, x="PC1", y="PC2", hover_name="country", title="PCA: 2D Projection"),
            use_container_width=True)
        st.write("PCA components summarize patterns across the selected numerical indicators. The component loadings help explain which variables contribute to each direction.")
    else:
        st.info("Choose at least two numerical variables.")

with tabs[7]:
    st.header("7. Insights and Final Report")
    for insight in generate_insights(snapshot, scorecard):
        st.write("• " + insight)
    st.write("**Project questions from the pitch:**")
    st.write("- Examine association between GDP per capita and life expectancy using scatterplots and correlation.")
    st.write("- Compare derived population growth with economic and health indicators.")
    st.write("- Use outlier detection, confidence intervals, tests and PCA to describe patterns and unusual observations.")
    st.write("**Limitations:** only three indicators are supplied; population age structure, dependency ratios, income groups and region are unavailable. Population growth is derived from annual totals. GDP is current US$, not inflation-adjusted.")
    if st.button("Generate report file"):
        path = create_report(snapshot, scorecard, year)
        with open(path, "rb") as file:
            st.download_button("Download report", file, file_name=f"ames_report_{year}.txt")
    st.write("Official WDI source: https://databank.worldbank.org/source/world-development-indicators")


with tabs[8]:
    st.header("India vs All Available Countries: GDP per Capita")
    st.write("This section compares India's GDP per capita with every country/economy that has a non-missing value in the supplied WDI workbook for the selected year.")
    st.info("GDP per capita is GDP divided by population, measured here in current US dollars. It is not the same as total GDP, and it does not directly measure household income or living costs.")
    gdp_year = st.select_slider("Year for all-country ranking", options=years, value=years[-1], key="gdp_comparison_year")
    ranking = rank_gdp_per_capita(data, gdp_year)
    india_summary = compare_india_to_all(ranking)
    if india_summary:
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("India's rank", f"{india_summary['rank']:,} / {india_summary['countries_counted']:,}")
        c2.metric("India GDP per capita", f"${india_summary['gdp_per_capita']:,.0f}")
        c3.metric("All-country median", f"${india_summary['median_gdp_per_capita']:,.0f}")
        c4.metric("India vs median", f"${india_summary['difference_from_median']:+,.0f}")
        st.caption(f"India is ranked by reported GDP per capita among {india_summary['countries_counted']} countries/economies with available values in {gdp_year}. Percentile position by rank: approximately {india_summary['percentile_position']:.1f}%. This is a descriptive ranking, not an official development classification.")
    else:
        st.warning("India has no GDP-per-capita value in the selected year in this workbook.")

    st.subheader("GDP per capita ranking")
    chart_scope = st.selectbox("How many ranked countries should appear in the chart?", [20, 50, 100, "All available countries"], index=1, key="gdp_chart_scope")
    if chart_scope == "All available countries":
        chart_data = ranking.copy()
        chart_height = max(700, 22 * len(chart_data))
    else:
        chart_data = ranking.head(int(chart_scope)).copy()
        india_in_chart = ranking.loc[ranking["country"].str.casefold() == "india"]
        if not india_in_chart.empty and not chart_data["country"].str.casefold().eq("india").any():
            chart_data = pd.concat([chart_data, india_in_chart], ignore_index=True).sort_values("gdp_per_capita", ascending=False)
        chart_height = max(500, 28 * len(chart_data))
    import plotly.express as px
    chart_data["highlight"] = chart_data["country"].apply(lambda name: "India" if name.casefold() == "india" else "Other countries")
    ranking_chart = px.bar(chart_data.sort_values("gdp_per_capita"), x="gdp_per_capita", y="country", color="highlight",
        hover_data={"rank": True, "country_code": True, "year": True, "gdp_per_capita": ":,.2f", "highlight": False},
        orientation="h", title=f"GDP per capita by country/economy — {gdp_year}",
        labels={"gdp_per_capita": "GDP per capita (current US$)", "country": "Country/economy", "highlight": "Country group"},
        color_discrete_map={"India": "#F28C28", "Other countries": "#2369A8"})
    ranking_chart.update_layout(
        template="plotly_white",
        height=chart_height,
        font=dict(
            family="Arial, sans-serif",
            size=12,
            color="#263746"
        ),
        title=dict(
            font=dict(size=20, color="#123B66"),
            x=0.02,
            xanchor="left"
        ),
        xaxis=dict(
            title=dict(
                text="GDP per capita (current US$)",
                font=dict(color="#123B66", size=14)
            ),
            tickfont=dict(color="#263746", size=12),
            gridcolor="#E1E7EE",
            zerolinecolor="#AAB8C5",
            automargin=True
        ),
        yaxis=dict(
            title=dict(
                text="Country/economy",
                font=dict(color="#123B66", size=14)
            ),
            tickfont=dict(color="#263746", size=12),
            categoryorder="total ascending",
            automargin=True
        ),
        legend=dict(
            title_text="",
            font=dict(color="#263746", size=12)
        ),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        margin=dict(l=140, r=30, t=75, b=70)
    )
    st.plotly_chart(ranking_chart, use_container_width=True)
    st.dataframe(ranking.round({"gdp_per_capita": 2}), use_container_width=True, height=420)
    st.download_button("Download all-country GDP-per-capita ranking CSV", ranking.to_csv(index=False).encode("utf-8"),
                       f"gdp_per_capita_ranking_{gdp_year}.csv", "text/csv")

    st.subheader("Compare India's trend with selected countries")
    available_countries = sorted(data["country"].dropna().unique().tolist())
    default_trend_countries = [name for name in ["India", "China", "United States", "Japan", "Germany"] if name in available_countries]
    trend_countries = st.multiselect("Choose countries for the trend chart", available_countries,
                                     default=default_trend_countries, key="gdp_trend_countries")
    if trend_countries:
        trend_data = get_country_trends(data, trend_countries)
        st.plotly_chart(line_chart(trend_data, "year", "gdp_per_capita", "country",
                                   "GDP per Capita Trend (current US$), 2016–2023"), use_container_width=True)
        st.dataframe(trend_data.pivot(index="year", columns="country", values="gdp_per_capita").round(2),
                     use_container_width=True)
    else:
        st.info("Select at least one country to display the trend chart.")

    st.subheader("How to interpret this comparison")
    st.markdown("""
    - **Rank 1** means the highest GDP per capita among the countries/economies with data for that year; rank order is not a measure of total economic size.
    - **Current US dollars** are affected by inflation and exchange-rate changes. A trend in this indicator is not an inflation-adjusted growth rate.
    - The workbook only covers **2016–2023** and the supplied indicators. Missing values are excluded from each year's ranking; the number of countries can therefore differ by year.
    - GDP per capita is an average and does not show how income is distributed within a country or account for differences in cost of living.
    - All figures and charts use the provided Excel workbook; this project does not replace or silently update the source data.
    """)
