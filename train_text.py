from pathlib import Path
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split

from src.text_features import extract_text_features


def main():
    df = pd.read_csv(Path("data/messages.csv"))

    X = pd.DataFrame(df["text"].apply(extract_text_features).tolist())
    y = df["label"].astype(int)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    print(f"Text Model Accuracy: {accuracy_score(y_test, preds):.2f}")
    print("\nClassification Report:")
    print(classification_report(y_test, preds, zero_division=0))

    models_dir = Path("models")
    models_dir.mkdir(exist_ok=True)
    joblib.dump(
        {"model": model, "feature_columns": list(X.columns)},
        models_dir / "phishing_text_model.joblib",
    )
    print("Saved trained text model to models/phishing_text_model.joblib")


if __name__ == "__main__":
    main()
