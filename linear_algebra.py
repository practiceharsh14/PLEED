"""Module 7: Matrix operations and Principal Component Analysis."""
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

def prepare_matrix(data, columns):
    """Create a numeric matrix and fill missing values with column medians."""
    frame = data[columns].apply(pd.to_numeric, errors="coerce")
    frame = frame.replace([np.inf, -np.inf], np.nan)
    return frame.fillna(frame.median()).fillna(0)

def mean_center(frame):
    """Subtract each variable's mean from its values."""
    return frame - frame.mean()

def run_pca(frame):
    """Standardize data and calculate PCA using eigenvalue decomposition."""
    standardized = StandardScaler().fit_transform(frame)
    covariance = np.cov(standardized, rowvar=False)
    eigenvalues, eigenvectors = np.linalg.eigh(covariance)
    order = np.argsort(eigenvalues)[::-1]
    eigenvalues = eigenvalues[order]
    eigenvectors = eigenvectors[:, order]
    explained = eigenvalues / eigenvalues.sum() if eigenvalues.sum() else eigenvalues
    scores = standardized @ eigenvectors
    loadings = pd.DataFrame(eigenvectors, index=frame.columns,
                            columns=[f"PC{i+1}" for i in range(len(frame.columns))])
    return covariance, eigenvalues, eigenvectors, explained, scores, loadings
