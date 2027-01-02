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

ai-digital-crime-scene-investigator/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
│   └── ARCHITECTURE.md
│
├── examples/
│   └── predict_example.py
│
├── intrusion_investigator/
│   ├── __init__.py
│   ├── predict.py
│   └── models/
│       ├── __init__.py
│       ├── lightgbm_v5.txt
│       ├── model_standard_scaler.pkl
│       ├── lightgbm_label_mapping.json
│       └── training_medians.json
│
├── notebooks/
│   └── 01_dataset_exploration.ipynb
│
├── tests/
│   └── test_predict.py
│
├── dist/
│   └── intrusion_investigator-1.0.0-py3-none-any.whl
│
├── DOCUMENTATION
├── README.md
├── pyproject.toml
└── requirements.txt


## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Thappatla-Pranitha/ai-digital-crime-scene-investigator.git

cd ai-digital-crime-scene-investigator
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**

```cmd
venv\Scripts\activate.bat
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 5. Run the prediction example

```bash
python examples/predict_example.py
```
## Using the Prediction Package

The project provides an installable Python package named
`intrusion_investigator`.

Example:

```python
from intrusion_investigator.predict import IntrusionPredictor

predictor = IntrusionPredictor()

## Run the Inference Pipeline

The project includes a standalone example to demonstrate how to load the trained model and generate predictions.

Run it from the project root:

**Windows:**
```powershell
python examples/predict_example.py
```

**Linux / macOS:**
```bash
python examples/predict_example.py
```

The script:
- Loads the trained LightGBM model.
- Uses the saved preprocessing artifacts.
- Creates two synthetic records with all 70 expected features.
- Generates attack predictions and confidence scores.

Example output:

```text
Intrusion Predictor loaded successfully.
Features: 70
Classes: 15

Intrusion Detection Results
-----------------------------------
Predicted_Attack  Confidence
          BENIGN    0.999845
          BENIGN    0.999845
```

**Note:** This example uses synthetic zero-valued records to demonstrate the inference pipeline. It does not represent actual network traffic or establish detection accuracy.

For real predictions, provide network flow records containing all 70 expected features.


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