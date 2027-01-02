
# System Architecture

## 1. Project Overview

AI Digital Crime Scene Investigator is a machine learning-based network intrusion detection system built using the CIC-IDS-2017 dataset.

It analyzes network flow features and classifies traffic into 15 categories, including benign traffic and different types of cyberattacks.

## 2. System Workflow

1. Load network flow data.
2. Validate the 70 input features.
3. Replace infinite values with missing values.
4. Impute missing values using training-set medians.
5. Apply the saved StandardScaler.
6. Pass the transformed features to the trained LightGBM V5 model.
7. Generate class probabilities.
8. Return the predicted attack category and confidence score.

## 3. Model Architecture

- Algorithm: LightGBM Multiclass Classification
- Model version: V5
- Number of input features: 70
- Number of output classes: 15
- Model format: LightGBM native text model

## 4. Preprocessing Artifacts

| Artifact | Purpose |
|---|---|
| model_standard_scaler.pkl | Feature scaling |
| training_medians.json | Missing-value imputation |
| lightgbm_label_mapping.json | Class-to-index mapping |
| lightgbm_v5.txt | Trained classification model |

All preprocessing artifacts were created during training and reused during inference.

## 5. Data Leakage Prevention

- Group-aware train, validation, and test splitting.
- Feature groups were kept separate across partitions.
- The scaler was fitted only on the model training partition.
- Missing-value medians were calculated using training data only.
- The final test set was kept untouched during model selection.

## 6. Inference Interface

The reusable inference module is located at:

`intrusion_investigator/predict.py`

It is distributed as an installable Python package named
`intrusion_investigator`.

The package provides the `IntrusionPredictor` class, which accepts
network flow features and returns:

- Predicted attack category.
- Model confidence score.

The trained model and preprocessing artifacts are stored inside:

`intrusion_investigator/models/`

The inference pipeline validates feature names, feature count,
and missing values before prediction.

The package can be imported using:

```python
from intrusion_investigator.predict import IntrusionPredictor
## 7. Technology Stack

- Python
- LightGBM
- Scikit-learn
- Pandas
- NumPy
- Joblib
- Jupyter Notebook

## 8. Limitations

- Performance depends on the CIC-IDS-2017 dataset and its traffic distribution.
- Rare attack classes have limited examples.
- XSS detection remains a weakness in final test evaluation.
- Prediction confidence is not a guarantee of correctness.
- The model has not yet been validated on live network traffic.

## 9. Future Improvements

- Improve detection of rare attack categories.
- Evaluate on additional network intrusion datasets.
- Add a real-time traffic ingestion interface.
- Build an interactive security investigation dashboard.
- Monitor model performance under changing network conditions.
