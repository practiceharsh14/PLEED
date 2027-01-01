# Global Development Scorecard — AMES + PDS Beginner Project

## Built from the supplied dataset and pitch
This project uses `data/P_Data_Extract_From_World_Development_Indicators.xlsx` directly. It does not download replacement data. The workbook has annual values from 2016 to 2023 for three WDI indicators:
- Population, total (`SP.POP.TOTL`)
- Life expectancy at birth, total (years) (`SP.DYN.LE00.IN`)
- GDP per capita (current US$) (`NY.GDP.PCAP.CD`)

Population growth percentage is derived from consecutive yearly population totals.

## Run the dashboard
1. Install Python 3.10 or newer.
2. Extract this folder.
3. Double-click `START_HERE.bat` on Windows, or run `bash start_here.sh` on macOS/Linux.
4. Keep the terminal open while using the dashboard.

Internet is required to install Python packages, but the dataset itself is included and does not need to be downloaded.

## Modules: each major concept has its own module
- `data_loader.py`: reads the Excel workbook and reshapes it into country-year rows.
- `data_understanding.py`: observation/variable counts, types, missingness and preview.
- `descriptive_analysis.py`: mean, median, variance, standard deviation, five-number summary, IQR and outliers.
- `visualizations.py`: reusable chart functions.
- `gdp_comparison.py`: ranks every country/economy with available GDP-per-capita data, summarizes India’s rank against the dataset median, and prepares selected-country trends.
- `probability_analysis.py`: basic, conditional and Bayes probability.
- `inferential_statistics.py`: confidence intervals, t-test, illustrative z-test, chi-square and one-way ANOVA.
- `linear_algebra.py`: matrix, centering, covariance, correlation, eigenvalues/eigenvectors and PCA.
- `scorecard.py`: exploratory composite score.
- `insights.py`: data-supported insights and limitations.
- `report.py`: creates a downloadable text report.
- `app.py`: imports and calls the functions in the modules.

## Scorecard definition
The classroom Development Health Index combines:
- Life expectancy score: 40%
- Log GDP per capita score: 40%
- Population-growth moderation score: 20%, where a rate closer to the selected-year median receives a higher score.

The score is illustrative, not official. Population growth closer to the median is an assumption, not a universal definition of development. Discuss this limitation in your presentation.

## India vs all countries: GDP-per-capita comparison
The **India GDP Comparison** dashboard tab ranks all available countries/economies for a chosen year, reports India’s rank and GDP per capita against the all-country median, lets you display the top 20/50/100 or all countries in an interactive bar chart, and compares 2016–2023 trends for countries you select. You can download the full ranking as CSV. The workbook contains GDP per capita in current US dollars, not total GDP.

## What the supplied dataset does not include
The supplied workbook does not have age structure, dependency ratios, income groups or regional classifications. Do not claim that the analysis directly measures those variables. It has three indicators and eight years (2016–2023).

## Statistical caution
The data are country-level observations, not a random sample. Interpret p-values cautiously. Correlation does not prove causation. GDP per capita is in current US dollars, so inflation and exchange-rate changes affect comparisons over time.
