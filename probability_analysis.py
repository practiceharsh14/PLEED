"""Module 5: Probability and Bayes' theorem."""
import pandas as pd

def add_events(data):
    """Create above-median GDP and life expectancy events for the selected year."""
    result = data.copy()
    result["high_gdp"] = result["gdp_per_capita"] >= result["gdp_per_capita"].median()
    result["high_life"] = result["life_expectancy"] >= result["life_expectancy"].median()
    return result

def probability(event):
    """Calculate probability as the proportion of True values."""
    event = event.dropna().astype(bool)
    return float(event.mean()) if len(event) else float("nan")

def conditional_probability(event_a, event_b):
    """Calculate P(A given B)."""
    event_b = event_b.fillna(False).astype(bool)
    if event_b.sum() == 0:
        return float("nan")
    return float(event_a[event_b].fillna(False).astype(bool).mean())

def bayes_probability(p_a, p_b_given_a, p_b_given_not_a):
    """Calculate P(A given B) using Bayes' theorem."""
    denominator = p_b_given_a * p_a + p_b_given_not_a * (1 - p_a)
    return (p_b_given_a * p_a / denominator) if denominator else float("nan")
