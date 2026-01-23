import pandas as pd
import joblib

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
)

from src.preprocessing import clean_text
from src.config import DATA_PATH, MODEL_PATH


def evaluate():
    model = joblib.load(MODEL_PATH)
    df = pd.read_csv(DATA_PATH).dropna()

    df["label"] = df["label"].map(
        lambda x: "FAKE" if str(x).lower() in ["fake", "0"] else "REAL"
    )

    df["text"] = df["text"].apply(clean_text)

    preds = model.predict(df["text"])

    print("Accuracy:", accuracy_score(df["label"], preds))
    print("Precision:", precision_score(df["label"], preds, pos_label="FAKE"))
    print("Recall:", recall_score(df["label"], preds, pos_label="FAKE"))
    print("F1:", f1_score(df["label"], preds, pos_label="FAKE"))
    print("Confusion Matrix:\n", confusion_matrix(df["label"], preds))


if __name__ == "__main__":
    evaluate()
