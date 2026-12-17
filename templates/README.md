
# PhishGuard AI – Website Security Scanner

## Overview
PhishGuard AI is a machine learning-based cybersecurity project that analyzes website URLs and predicts whether they are legitimate or potentially phishing websites.

## Features
- URL scanning and validation
- Phishing URL detection using Machine Learning
- Random Forest Classification
- Prediction confidence display
- Scan history using SQLite
- Downloadable CSV scan reports
- Interactive Flask dashboard

## Technologies Used
- Python
- Flask
- Machine Learning
- Scikit-learn
- Pandas
- SQLite
- HTML
- CSS

## Machine Learning
Algorithm: Random Forest Classifier

Dataset: URL-based phishing dataset

Evaluation Accuracy: Approximately 83% on the current test split.

Note: This is an experimental project. Predictions may be incorrect and should not be treated as proof that a website is safe.

## How to Run

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies.
4. Run the Flask application.

```bash
pip install -r requirements.txt
python app.py
```

5. Open http://127.0.0.1:5000 in your browser.

## Project Purpose
To demonstrate how machine learning can support cybersecurity by identifying potentially malicious website URLs.
