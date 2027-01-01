# Beginner Guide: Functions, Modules and AMES Concepts

## A user-defined function
```python
def calculate_mean(numbers):
    total = sum(numbers)
    count = len(numbers)
    return total / count
```
`numbers` is a parameter. `return` sends the result back to the code that called the function.

## Import a function from a user-defined module
```python
from descriptive_analysis import analyze_column

result = analyze_column(data["life_expectancy"])
print(result)
```
`descriptive_analysis.py` is the user-created module. The main dashboard imports functions instead of copying their code.

## How to read the project
1. Start with `app.py` to see which modules are imported.
2. Open a module such as `descriptive_analysis.py`.
3. Read one function at a time: inputs, operation, returned result.
4. Run the dashboard and compare the result to the chart/table.

## Concepts
- Mean and median describe central tendency.
- Variance, standard deviation and IQR describe spread.
- Five-number summary: minimum, Q1, median, Q3, maximum.
- IQR outlier rule: below Q1−1.5×IQR or above Q3+1.5×IQR.
- Probability is an observed fraction; conditional probability restricts the rows to an event.
- Bayes' theorem reverses a conditional probability.
- Confidence intervals express uncertainty under assumptions.
- t-test compares a mean to a reference; chi-square checks association of categorical groups; ANOVA compares group means.
- A z-test is included as a teaching demonstration and requires a known population standard deviation. Here the user supplies an assumed value because the workbook does not provide a known population SD.
- PCA uses standardized numeric data, covariance, eigenvalues and eigenvectors to summarize variation.

## Scope limitation
This dataset cannot directly analyze population age structure, dependency ratios, income groups or regional differences because those variables are absent.


## India GDP comparison module
`gdp_comparison.py` contains small user-defined functions:
- `rank_gdp_per_capita(data, year)` accepts the prepared data and a year, sorts countries from highest to lowest GDP per capita, assigns a rank, and returns a table.
- `compare_india_to_all(ranking)` finds India's rank and compares its value with the dataset median.
- `get_country_trends(data, countries)` filters annual values for the countries selected in the dashboard.

The dashboard imports these functions with `from gdp_comparison import ...`. The ranking excludes missing GDP-per-capita values for the chosen year. GDP per capita in current US dollars is not total GDP, is not adjusted for inflation, and does not account for cost-of-living differences.
