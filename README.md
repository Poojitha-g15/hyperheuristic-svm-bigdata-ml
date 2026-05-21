# Dual-Purpose Hyper-Heuristic SVM for Big Data Security

A cleaned, recruiter-friendly machine learning project based on the published work titled:

**DUAL-PURPOSE HYPER-HEURISTIC SUPPORT VECTOR MACHINE DESIGNED FOR ADDRESSING CYBER SECURITY ISSUES IN BIG DATA ENVIRONMENTS**

Repository name used for GitHub:

```text
hyperheuristic-svm-bigdata-ml
```

## Project Summary

This project demonstrates a machine learning approach for classifying security-related events in large-scale data environments. It uses a Support Vector Machine model and a simple hyper-heuristic selection layer that compares multiple SVM configurations, then selects the model that balances classification quality and false-positive control.

The portfolio version is intentionally cleaned. It includes source code, a sample dataset, a clear README, and setup instructions. Private college files, internal documents, and raw certificates are not included.

## Publication Details

- **Official paper title:** DUAL-PURPOSE HYPER-HEURISTIC SUPPORT VECTOR MACHINE DESIGNED FOR ADDRESSING CYBER SECURITY ISSUES IN BIG DATA ENVIRONMENTS
- **Author:** G. Poojitha
- **Publication:** Industrial Engineering Journal
- **Volume/Issue:** Volume 53, Issue 5, No. 4, May 2024
- **Conference presentation:** International Conference on Artificial Intelligence and Its Emerging Areas 2K24
- **Paper ID:** NECICAIEA-2K24-022

> Note: Keep publication certificates or college documents out of the public repository unless they are sanitized and you are allowed to share them.

## What This Project Shows

- Machine learning classification
- Support Vector Machine modeling
- Hyper-heuristic model selection
- Cybersecurity event categorization
- Big data security problem framing
- Python-based ML workflow
- Clean GitHub documentation

## Problem Statement

Big data environments generate large volumes of network, application, and authentication events. Manually identifying suspicious events is difficult because attack patterns can vary and false positives can waste analyst time.

This project uses an SVM-based classifier to categorize security events such as:

- Benign activity
- Denial-of-service behavior
- Malware-like behavior
- Phishing-related events
- Brute-force login attempts
- Data exfiltration indicators

## How the Model Works

The project uses both text and numeric features.

### Input features

| Feature | Description |
|---|---|
| `event_text` | Event description or alert message |
| `packets_per_second` | Approximate traffic intensity |
| `failed_logins` | Failed authentication count |
| `entropy_score` | Indicator of randomness or suspicious encoding |
| `unique_ports` | Number of unique ports involved |

### Model approach

1. Convert event text into TF-IDF features.
2. Scale numeric security features.
3. Train multiple candidate SVM configurations.
4. Evaluate candidates using cross-validation.
5. Select the best model using a dual-objective score.
6. Save the final model for prediction.

## Tech Stack

- Python
- pandas
- scikit-learn
- joblib
- HTML/CSS for project showcase
- Git and GitHub

## Folder Structure

```text
hyperheuristic-svm-bigdata-ml/
├── data/
│   └── sample_network_events.csv
├── docs/
│   ├── BEFORE_PUSHING_CHECKLIST.md
│   ├── REPORT_SUMMARY.md
│   └── TEAM_CONTRIBUTIONS_TEMPLATE.md
├── models/
│   └── .gitkeep
├── src/
│   ├── hyperheuristic_svm.py
│   ├── predict.py
│   └── train_model.py
├── index.html
├── styles.css
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run in VS Code

### 1. Open the project

Open VS Code, then select:

```text
File > Open Folder > hyperheuristic-svm-bigdata-ml
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate it on Mac:

```bash
source .venv/bin/activate
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install requirements

```bash
pip install -r requirements.txt
```

### 4. Train the model

```bash
python3 src/train_model.py
```

This trains candidate SVM models, selects the best one, and saves the selected model to:

```text
models/hyperheuristic_svm_pipeline.joblib
```

### 5. Run a prediction

```bash
python3 src/predict.py \
  --text "many failed ssh login attempts from unknown address" \
  --packets 300 \
  --failed-logins 90 \
  --entropy 4.8 \
  --ports 2
```

Example output:

```json
{
  "prediction": "brute_force",
  "confidence": 0.82,
  "class_probabilities": {
    "benign": 0.02,
    "brute_force": 0.82,
    "data_exfiltration": 0.03,
    "dos": 0.04,
    "malware": 0.05,
    "phishing": 0.04
  }
}
```

## Open the Project Showcase Page

You can open `index.html` in a browser to view a simple recruiter-friendly summary page.

In VS Code:

1. Install the **Live Server** extension.
2. Right-click `index.html`.
3. Click **Open with Live Server**.

## Before Pushing to GitHub

Check `docs/BEFORE_PUSHING_CHECKLIST.md` first.

Recommended public files:

- Source code
- README
- Sample dataset
- Requirements file
- Report summary
- Sanitized screenshots if available

Avoid uploading:

- Raw certificates with sensitive information
- Internal college documents
- Personal IDs
- Marksheets
- Private email/phone details
- Large or copyrighted datasets

## Team Project Note

This was a team project. Add your teammate's name and contribution before final submission.

Suggested format:

```text
Team Members:
- G. Poojitha: machine learning workflow, documentation, publication contribution
- Add teammate name: add contribution here
```

## Future Improvements

- Replace sample dataset with a larger cleaned dataset
- Add dataset source documentation
- Add confusion matrix and evaluation charts
- Add a Streamlit dashboard
- Add experiment tracking
- Add Docker support
- Add unit tests for the ML pipeline

## License and Usage

This portfolio version is for educational and demonstration purposes. Confirm dataset and publication sharing permissions before adding external research files or certificates.
