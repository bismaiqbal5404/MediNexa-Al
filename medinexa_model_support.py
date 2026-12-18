"""Preprocessing helpers used by the MEDINEXA diabetes model."""
import numpy as np
from sklearn.base import BaseEstimator, TransformerMixin

ZERO_COLUMNS = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]


def create_features(X):
    """Create the two engineered features expected by the trained model."""
    X = X.copy()
    X["Glucose_BMI"] = X["Glucose"] * X["BMI"]
    X["Age_Glucose"] = X["Age"] * X["Glucose"]
    return X


class ZeroToNaN(BaseEstimator, TransformerMixin):
    """Replace invalid zero measurements with NaN before median imputation."""
    def fit(self, X, y=None):
        return self

    def transform(self, X):
        X = X.copy()
        for col in ZERO_COLUMNS:
            if col in X.columns:
                X[col] = X[col].replace(0, np.nan)
        return X
