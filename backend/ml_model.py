import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LinearRegression

# TRAIN FUNCTION
def train_model():
    df = pd.read_csv("dataset.csv")

    df["combined"] = df["resume"] + " " + df["jd"]

    vectorizer = TfidfVectorizer(max_features=5000, stop_words="english")
    X = vectorizer.fit_transform(df["combined"])

    y = df["score"]

    model = LinearRegression()
    model.fit(X, y)

    # SAVE MODEL
    joblib.dump(model, "backend/model.pkl")
    joblib.dump(vectorizer, "backend/vectorizer.pkl")

    print("Model trained & saved!")


# LOAD MODEL 
model = joblib.load("backend/model.pkl")
vectorizer = joblib.load("backend/vectorizer.pkl")


# PREDICT FUNCTION
def predict_score(resume_text, jd_text):
    combined_input = [resume_text + " " + jd_text]
    X_input = vectorizer.transform(combined_input)

    prediction = model.predict(X_input)[0]

    return float(max(0, min(100, round(prediction, 2))))


# RUN TRAINING 
if __name__ == "__main__":
    train_model()

    print("Model tarined successfully!")