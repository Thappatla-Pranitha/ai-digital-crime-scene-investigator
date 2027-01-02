
import sys
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

# Add project root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from intrusion_investigator.predict import IntrusionPredictor


class TestIntrusionPredictor(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # Load the saved model and preprocessing artifacts once
        cls.predictor = IntrusionPredictor()

    def create_sample(self, rows=1):
        # Create synthetic input with all 70 expected features
        return pd.DataFrame(
            0.0,
            index=range(rows),
            columns=self.predictor.scaler_features
        )

    def test_prediction_output_shape(self):
        data = self.create_sample(rows=3)

        result = self.predictor.predict(data)

        self.assertEqual(result.shape, (3, 2))

    def test_prediction_columns(self):
        data = self.create_sample()

        result = self.predictor.predict(data)

        self.assertEqual(
            list(result.columns),
            ["Predicted_Attack", "Confidence"]
        )

    def test_confidence_is_valid(self):
        data = self.create_sample(rows=3)

        result = self.predictor.predict(data)

        self.assertTrue(result["Confidence"].between(0, 1).all())

    def test_missing_values_are_handled(self):
        data = self.create_sample(rows=2)
        data.loc[0, "Flow Bytes/s"] = np.nan
        data.loc[1, "Flow Packets/s"] = np.inf

        result = self.predictor.predict(data)

        self.assertEqual(len(result), 2)
        self.assertFalse(result.isna().any().any())

    def test_missing_feature_is_rejected(self):
        data = self.create_sample()
        data = data.drop(columns=["Destination Port"])

        with self.assertRaises(ValueError):
            self.predictor.predict(data)

    def test_empty_input_is_rejected(self):
        data = self.create_sample(rows=0)

        with self.assertRaises(ValueError):
            self.predictor.predict(data)

    def test_target_label_is_rejected(self):
        data = self.create_sample()
        data["Label"] = "BENIGN"

        with self.assertRaises(ValueError):
            self.predictor.predict(data)
            
            
    def test_single_dictionary_input(self):
        data = {
            feature: 0.0
            for feature in self.predictor.scaler_features
        }

        result = self.predictor.predict(data)

        self.assertEqual(result.shape, (1, 2))

    def test_reordered_features(self):
        data = self.create_sample()
        data = data[list(reversed(data.columns))]

        result = self.predictor.predict(data)

        self.assertEqual(result.shape, (1, 2))

    def test_duplicate_features_are_rejected(self):
        data = self.create_sample()

        data["Destination Port Copy"] = data["Destination Port"]
        data = data.rename(
            columns={"Destination Port Copy": "Destination Port"}
        )

        with self.assertRaises(ValueError):
            self.predictor.predict(data)



if __name__ == "__main__":
    unittest.main()
