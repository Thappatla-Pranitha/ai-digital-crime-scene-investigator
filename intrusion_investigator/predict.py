
from pathlib import Path
import json

import joblib
import lightgbm as lgb
import numpy as np
import pandas as pd


# --------------------------------------------------
# 1. Project paths
# --------------------------------------------------

# --------------------------------------------------
# 1. Package paths
# --------------------------------------------------

PACKAGE_DIR = Path(__file__).resolve().parent
MODEL_DIR = PACKAGE_DIR / "models"

MODEL_PATH = MODEL_DIR / "lightgbm_v5.txt"
SCALER_PATH = MODEL_DIR / "model_standard_scaler.pkl"
LABEL_MAP_PATH = MODEL_DIR / "lightgbm_label_mapping.json"
MEDIANS_PATH = MODEL_DIR / "training_medians.json"

# --------------------------------------------------
# 2. Intrusion prediction pipeline
# --------------------------------------------------

class IntrusionPredictor:

    def __init__(self):

        # Load trained model and preprocessing artifacts
        self.model = lgb.Booster(model_file=str(MODEL_PATH))
        self.scaler = joblib.load(SCALER_PATH)

        with open(LABEL_MAP_PATH, "r", encoding="utf-8") as file:
            self.label_map = json.load(file)

        with open(MEDIANS_PATH, "r", encoding="utf-8") as file:
            self.medians = json.load(file)

        # Convert label mapping into class-index order
        self.class_names = [
            name
            for name, index in sorted(
                self.label_map.items(),
                key=lambda item: item[1]
            )
        ]

        # Original scaler feature names
        self.scaler_features = self.scaler.feature_names_in_.tolist()

        # LightGBM feature names
        self.model_features = self.model.feature_name()

        # Verify feature mapping and order
        normalized_features = [
            name.replace(" ", "_")
            for name in self.scaler_features
        ]

        if normalized_features != self.model_features:
            raise ValueError(
                "Scaler and LightGBM feature names or order do not match."
            )

        if self.scaler.n_features_in_ != len(self.model_features):
            raise ValueError("Unexpected scaler feature count.")

        if len(self.class_names) != self.model.num_model_per_iteration():
            raise ValueError("Model and label mapping class counts differ.")

        if not set(self.medians).issubset(self.scaler_features):
            raise ValueError("Median feature names do not match scaler.")

        # Map model feature names back to original scaler names.
        # This handles underscores that legitimately exist in feature names.
        self.model_to_scaler_names = {
            model_name: scaler_name
            for scaler_name, model_name in zip(
                self.scaler_features,
                self.model_features
            )
        }

        print("Intrusion Predictor loaded successfully.")
        print(f"Features: {len(self.scaler_features)}")
        print(f"Classes: {len(self.class_names)}")

    # --------------------------------------------------
    # 3. Prediction function
    # --------------------------------------------------

    def predict(self, data):

        """
        Predict network traffic classes.

        Parameters
        ----------
        data : pandas.DataFrame, pandas.Series, or dict
            Raw network flow features.

        Returns
        -------
        pandas.DataFrame
            Predicted attack labels and confidence scores.
        """

        # Accept a single record or multiple records
        if isinstance(data, dict):
            data = pd.DataFrame([data])

        elif isinstance(data, pd.Series):
            data = data.to_frame().T

        elif not isinstance(data, pd.DataFrame):
            raise TypeError(
                "Input must be a DataFrame, Series, or dictionary."
            )

        if data.empty:
            raise ValueError("Input data cannot be empty.")

        data = data.copy()

        # Target label must not be supplied as an input feature
        if "Label" in data.columns:
            raise ValueError(
                "Input must contain features only, not the target Label."
            )

        # Convert LightGBM-style names to exact scaler names.
        # Do not replace underscores globally.
        data.columns = [
            self.model_to_scaler_names.get(column, column)
            for column in data.columns
        ]

        # Check for duplicate columns
        if data.columns.duplicated().any():
            raise ValueError("Duplicate feature names found.")

        # Validate all 70 features
        missing_features = [
            name
            for name in self.scaler_features
            if name not in data.columns
        ]

        extra_features = [
            name
            for name in data.columns
            if name not in self.scaler_features
        ]

        if missing_features or extra_features:
            raise ValueError(
                f"Feature mismatch. "
                f"Missing: {missing_features}; "
                f"Unexpected: {extra_features}"
            )

        # Restore exact training feature order
        X = data[self.scaler_features].copy()

        # Validate numeric values
        for column in X.columns:
            X[column] = pd.to_numeric(
                X[column],
                errors="raise"
            )

        # Replace positive and negative infinity with NaN
        X = X.replace([np.inf, -np.inf], np.nan)

        # Impute using training-only medians
        X = X.fillna(self.medians)

        # Reject unexpected missing values
        if X.isna().any().any():
            missing_columns = X.columns[
                X.isna().any()
            ].tolist()

            raise ValueError(
                f"Missing values remain in: {missing_columns}"
            )

        # Apply saved StandardScaler exactly once
        X_scaled = self.scaler.transform(X)

        # Convert scaled data into LightGBM's feature format
        X_scaled = pd.DataFrame(
            X_scaled,
            columns=self.model_features,
            index=X.index
        )

        # Generate class probabilities
        probabilities = self.model.predict(X_scaled)

        # Find predicted class and confidence
        predicted_indices = np.argmax(
            probabilities,
            axis=1
        )

        confidence_scores = np.max(
            probabilities,
            axis=1
        )

        # Return predictions
        results = pd.DataFrame(
            {
                "Predicted_Attack": [
                   self.class_names[index]
                    for index in predicted_indices
                ],
                "Confidence": confidence_scores
            },
            index=data.index
        )

        return results
