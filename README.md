# AI Phishing URL & Text Detector

A modular, command-line machine learning tool built with Python and Scikit-Learn that detects phishing threats in both **URLs** and **text messages** (SMS, emails, and chat alerts) using Random Forest classifiers and domain-specific feature engineering.

## Project Structure

- `data/` — Labeled datasets (`urls.csv` and `messages.csv`)
- `models/` — Saved Random Forest models (`phishing_model.joblib` and `phishing_text_model.joblib`)
- `src/` — Feature extraction modules (`features.py` and `text_features.py`)
- `train.py` & `predict.py` — URL model training and prediction pipeline
- `train_text.py` & `predict_text.py` — Text model training and prediction pipeline
- `cli.py` — Unified command-line interface (`--url` / `--text`)

## Setup & Installation

    git clone [https://github.com/dharanireddy862-AI/phishing-detector.git](https://github.com/dharanireddy862-AI/phishing-detector.git)
    cd phishing-detector
    python -m venv venv
    .\venv\Scripts\Activate.ps1
    pip install -r requirements.txt

## Usage

Train both models:

    python train.py
    python train_text.py

Scan a URL or message from the terminal:

    python cli.py --url "[http://secure-login-update-account.xyz/verify](http://secure-login-update-account.xyz/verify)"
    python cli.py --text "URGENT: Your bank account will be suspended in 24 hours. Verify KYC now!"