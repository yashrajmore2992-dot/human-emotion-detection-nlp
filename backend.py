
import re
import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

model = joblib.load(BASE_DIR / "emotion_model.pkl")

tfidf = joblib.load(BASE_DIR / "tfidf_vectorizer.pkl")

emotion_labels = joblib.load(BASE_DIR / "emotion_labels.pkl")


def clean_text(text):

    text = text.lower()

    text = re.sub(
        r'https?://\S+|www\.\S+',
        '',
        text
    )

    text = re.sub(
        r"[^a-zA-Z\s']",
        ' ',
        text
    )

    text = re.sub(
        r'\s+',
        ' ',
        text
    ).strip()

    return text


def predict_emotion(text):

    if not isinstance(text, str) or not text.strip():
        raise ValueError("Please enter valid text.")

    cleaned_text = clean_text(text)

    if not cleaned_text:
        raise ValueError("Please enter meaningful text.")

    vector = tfidf.transform([cleaned_text])

    prediction = model.predict(vector)[0]

    emotion = emotion_labels[int(prediction)]

    probabilities = model.predict_proba(vector)[0]

    predicted_index = list(model.classes_).index(prediction)

    confidence = probabilities[predicted_index] * 100

    return {
        "original_text": text,
        "cleaned_text": cleaned_text,
        "emotion": emotion,
        "confidence": round(float(confidence), 2)
    }
