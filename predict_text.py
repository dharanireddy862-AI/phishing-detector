from pathlib import Path
import joblib
import pandas as pd

from src.text_features import extract_text_features

MODEL_PATH = Path("models/phishing_text_model.joblib")


def load_artifact():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Text model not found at models/phishing_text_model.joblib. Run 'python train_text.py' first."
        )
    return joblib.load(MODEL_PATH)


def predict_text(text: str, artifact=None) -> dict:
    if artifact is None:
        artifact = load_artifact()

    model = artifact["model"]
    feature_columns = artifact["feature_columns"]

    features = extract_text_features(text)
    X_new = pd.DataFrame([features])[feature_columns]

    pred = int(model.predict(X_new)[0])
    confidence = float(model.predict_proba(X_new)[0][pred])

    return {
        "text": text,
        "prediction": "Phishing" if pred == 1 else "Legitimate",
        "label": pred,
        "confidence": round(confidence, 4),
    }


def main():
    artifact = load_artifact()
    samples = [
        "Can we push the GitHub commit before 8 PM tonight?",
        "ALERT: Your account is locked! Click http://verify-login-now.xyz to confirm immediately.",
    ]
    for msg in samples:
        res = predict_text(msg, artifact=artifact)
        print(f"\"{res['text']}\" -> {res['prediction']} (confidence: {res['confidence']:.2%})")


if __name__ == "__main__":
    main()