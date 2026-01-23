import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

from src.preprocessing import clean_text
from src.config import DATA_PATH, MODEL_PATH


def load_data():
    df = pd.read_csv(DATA_PATH)
    df = df.dropna()

    df["label"] = df["label"].map(
        lambda x: "FAKE" if str(x).lower() in ["fake", "0"] else "REAL"
    )

    df["text"] = df["text"].apply(clean_text)
    return df


def train_model():
    df = load_data()

    X_train, X_test, y_train, y_test = train_test_split(
        df["text"],
        df["label"],
        test_size=0.2,
        random_state=42,
        stratify=df["label"]
    )

    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(max_features=5000, ngram_range=(1, 2))),
        ("model", LogisticRegression(max_iter=1000))
    ])

    pipeline.fit(X_train, y_train)

    joblib.dump(pipeline, MODEL_PATH)
    print("✅ Model trained and saved at:", MODEL_PATH)


if __name__ == "__main__":
    train_model()
