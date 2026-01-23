from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "fake_news.csv"
MODEL_PATH = BASE_DIR / "models" / "fake_news_model.joblib"
