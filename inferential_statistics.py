"""Module 6: Confidence intervals and hypothesis tests."""
import numpy as np
from scipy import stats
import pandas as pd

def mean_confidence_interval(values, confidence=0.95):
    """Calculate a t confidence interval for the mean."""
    x = pd.to_numeric(pd.Series(values), errors="coerce").dropna().to_numpy()
    if len(x) < 2:
        return (np.nan, np.nan, np.nan)
    mean = x.mean()
    low, high = stats.t.interval(confidence, len(x)-1, loc=mean, scale=stats.sem(x))
    return mean, low, high

def one_sample_t_test(values, reference):
    """Test whether a sample mean differs from a chosen reference value."""
    x = pd.to_numeric(pd.Series(values), errors="coerce").dropna().to_numpy()
    if len(x) < 2:
        return np.nan, np.nan
    result = stats.ttest_1samp(x, popmean=reference)
    return float(result.statistic), float(result.pvalue)

def chi_square_test(data, category, event):
    """Test whether two categorical variables are associated."""
    table = pd.crosstab(data[category], data[event])
    if table.shape[0] < 2 or table.shape[1] < 2:
        return np.nan, np.nan, table
    statistic, p_value, _, _ = stats.chi2_contingency(table)
    return float(statistic), float(p_value), table

def one_way_anova(groups):
    """Compare mean life expectancy across multiple groups."""
    valid_groups = [pd.to_numeric(pd.Series(g), errors="coerce").dropna().to_numpy()
                    for g in groups]
    valid_groups = [g for g in valid_groups if len(g) > 1]
    if len(valid_groups) < 2:
        return np.nan, np.nan
    statistic, p_value = stats.f_oneway(*valid_groups)
    return float(statistic), float(p_value)

def proportion_confidence_interval(successes, total):
    """Approximate 95% confidence interval for a proportion."""
    if total == 0:
        return (np.nan, np.nan, np.nan)
    p = successes / total
    margin = 1.96 * np.sqrt(p * (1-p) / total)
    return p, max(0, p-margin), min(1, p+margin)

def one_sample_z_test(values, reference, known_sd):
    """A z-test for a mean when a known population standard deviation is supplied."""
    x = pd.to_numeric(pd.Series(values), errors="coerce").dropna().to_numpy()
    if len(x) == 0 or known_sd <= 0:
        return np.nan, np.nan
    z = (x.mean() - reference) / (known_sd / np.sqrt(len(x)))
    return float(z), float(2 * stats.norm.sf(abs(z)))
