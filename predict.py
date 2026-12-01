from pathlib import Path
import joblib
import pandas as pd

from src.features import extract_url_features

MODEL_PATH = Path("models/phishing_model.joblib")


def load_artifact():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Model artifact not found at models/phishing_model.joblib. Run 'python train.py' first."
        )
    return joblib.load(MODEL_PATH)


def predict_url(url: str, artifact=None) -> dict:
    if artifact is None:
        artifact = load_artifact()

    model = artifact["model"]
    feature_columns = artifact["feature_columns"]

    features = extract_url_features(url)
    X_new = pd.DataFrame([features])[feature_columns]

    pred = int(model.predict(X_new)[0])
    probabilities = model.predict_proba(X_new)[0]
    confidence = float(probabilities[pred])

    return {
        "url": url,
        "prediction": "Phishing" if pred == 1 else "Legitimate",
        "label": pred,
        "confidence": round(confidence, 4),
    }


def main():
    artifact = load_artifact()
    sample_urls = [
        "https://docs.python.org/3/",
        "http://secure-login-update-account.xyz/verify",
    ]
    for sample in sample_urls:
        result = predict_url(sample, artifact=artifact)
        print(
            f"{result['url']} -> {result['prediction']} (confidence: {result['confidence']:.2%})"
        )


if __name__ == "__main__":
    main()