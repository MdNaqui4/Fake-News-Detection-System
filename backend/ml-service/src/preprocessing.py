import re
import nltk
from nltk.corpus import stopwords

nltk.download("stopwords")
STOP_WORDS = set(stopwords.words("english"))

def clean_text(text: str) -> str:
    """
    Clean and normalize text data
    """
    if not text:
        return ""

    text = text.lower()
    text = re.sub(r"http\S+", "", text)       # remove URLs
    text = re.sub(r"[^a-z\s]", "", text)      # remove punctuation/numbers
    text = re.sub(r"\s+", " ", text).strip()  # remove extra spaces

    words = [
        word for word in text.split()
        if word not in STOP_WORDS
    ]

    return " ".join(words)
