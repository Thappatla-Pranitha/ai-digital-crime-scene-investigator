
# import sys
# from pathlib import Path

import pandas as pd

# # Add the project root to Python's import path
# PROJECT_ROOT = Path(__file__).resolve().parents[1]
# sys.path.insert(0, str(PROJECT_ROOT))

from intrusion_investigator.predict import IntrusionPredictor


def main():
    # Load the trained model and preprocessing artifacts
    predictor = IntrusionPredictor()

    # Create two synthetic records with all 70 expected features
    sample = pd.DataFrame(
        0.0,
        index=range(2),
        columns=predictor.scaler_features
    )

    # Generate predictions
    results = predictor.predict(sample)

    print("\nIntrusion Detection Results")
    print("-" * 35)
    print(results.to_string(index=False))


if __name__ == "__main__":
    main()
