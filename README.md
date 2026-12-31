# AI Digital Crime Scene Investigator

**An ML-powered Network Intrusion Detection System using LightGBM and CIC-IDS-2017**

[![Python](https://img.shields.io/badge/Python-3.13-blue)](https://www.python.org/)
[![LightGBM](https://img.shields.io/badge/LightGBM-4.7.0-green)](https://lightgbm.readthedocs.io/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.10.0-orange)](https://scikit-learn.org/)

## Overview

AI Digital Crime Scene Investigator is a machine learning project designed to analyze network traffic and identify potential cyberattacks.

Built using the CIC-IDS-2017 dataset, the system classifies network traffic into 15 categories, distinguishing benign activity from different types of malicious behavior.

The project focuses on data preprocessing, duplicate investigation, leakage-safe dataset splitting, model experimentation, evaluation, and reusable inference.

## Problem Statement

Network traffic contains patterns that can indicate malicious activity. Identifying these patterns accurately is important for cybersecurity monitoring.

This project explores how machine learning can classify network flow records and help identify suspicious traffic.

## Dataset

**CIC-IDS-2017**

- Original records: 2,830,743
- Input features: 70
- Target classes: 15
- Dataset type: Network flow records

The original dataset is not included in this repository because of its size.

## Methodology

1. **Data Exploration:** Investigated network traffic features, class distributions, missing values, and infinite values.
2. **Data Cleaning:** Handled missing and infinite values using training-derived preprocessing rules.
3. **Duplicate Investigation:** Identified duplicate feature groups and investigated conflicting labels using SHA-256 hashing and SQLite.
4. **Data Splitting:** Used group-aware train, validation, and test partitions to prevent feature-group leakage.
5. **Feature Scaling:** Fitted StandardScaler exclusively on the model training partition.
6. **Model Development:** Experimented with SGD-based classification and LightGBM.
7. **Model Evaluation:** Compared model performance and investigated class-wise errors.
8. **Inference Pipeline:** Developed a reusable Python prediction module using the final trained model.

## Model Performance

**Final model: LightGBM V5**

Evaluation was performed on the untouched test set.

| Metric | Test Result |
|---|---:|
| Accuracy | 99.8910% |
| Macro F1-score (15 classes) | 88.6702% |
| Weighted F1-score | 99.8880% |

### Important Class-wise Findings

| Attack category | Recall |
|---|---:|
| BENIGN | 99.93% |
| DDoS | 99.96% |
| DoS Hulk | 99.98% |
| PortScan | 99.98% |
| Bot | 76.41% |
| Web Attack – Brute Force | 84.19% |
| Web Attack – XSS | 31.94% |

**Key observation:** Overall accuracy is high, but performance varies across attack categories. XSS detection remains a significant weakness, demonstrating why class-wise evaluation is important for imbalanced cybersecurity datasets.

Some rare classes have very few test examples, so their reported metrics should be interpreted cautiously.

## Technology Stack

- **Programming:** Python
- **Machine Learning:** LightGBM, Scikit-learn
- **Data Processing:** Pandas, NumPy
- **Database:** SQLite
- **Model Persistence:** Joblib
- **Development:** Jupyter Notebook, VS Code
- **Version Control:** Git and GitHub

## Project Structure

```text
ai-digital-crime-scene-investigator/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
│   └── ARCHITECTURE.md
│
├── models/
│   ├── lightgbm_v5.txt
│   ├── model_standard_scaler.pkl
│   ├── lightgbm_label_mapping.json
│   └── training_medians.json
│
├── notebooks/
│   └── 01_dataset_exploration.ipynb
│
├── src/
│   └── predict.py
│
├── tests/
│
├── DOCUMENTATION
├── README.md
└── requirements.txt
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Thappatla-Pranitha/ai-digital-crime-scene-investigator.git

cd ai-digital-crime-scene-investigator
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Inference Pipeline

The reusable prediction interface is available in `src/predict.py`.

Example:

```python
import pandas as pd
from src.predict import IntrusionPredictor

# Initialize the trained model
predictor = IntrusionPredictor()

# Create sample network flow records
sample = pd.DataFrame(
    0.0,
    index=range(2),
    columns=predictor.scaler_features
)

# Generate predictions
results = predictor.predict(sample)

print(results)
```

Example output:

```text
  Predicted_Attack  Confidence
0           BENIGN    0.999845
1           BENIGN    0.999845
```

**Note:** The example uses synthetic zero-valued records to demonstrate the inference interface, not to represent actual network traffic.

For real predictions, provide raw network flow records containing all 70 expected features.

## Limitations

- The model is trained and evaluated on CIC-IDS-2017 data.
- Real-world network traffic performance has not yet been established.
- Rare attack categories have limited representation.
- XSS detection requires further improvement.
- Prediction confidence is not a guarantee of correctness.

## Future Improvements

- Improve detection of minority attack categories.
- Evaluate using additional intrusion detection datasets.
- Explore explainable AI for identifying important attack indicators.
- Develop a real-time network traffic analysis interface.
- Build an interactive cybersecurity investigation dashboard.

## Author

**Pranitha Thappatla**

- GitHub: https://github.com/Thappatla-Pranitha
- LinkedIn: https://www.linkedin.com/in/pranitha-thappatla-686828323/

---

*An ongoing machine learning project focused on network security, intrusion detection, and practical AI engineering.*