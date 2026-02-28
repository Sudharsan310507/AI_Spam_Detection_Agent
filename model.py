import pandas as pd
import re
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Sample training dataset
data = {
    "email": [
        "Congratulations you won a lottery",
        "Meeting tomorrow at 10am",
        "Claim your free prize now",
        "Project discussion update",
        "Win money instantly",
        "Please review document"
    ],
    "label": [
        "spam",
        "not spam",
        "spam",
        "not spam",
        "spam",
        "not spam"
    ]
}

df = pd.DataFrame(data)

# Text preprocessing
def preprocess(text):
    text = text.lower()
    text = re.sub(r'\W', ' ', text)
    return text

df["email"] = df["email"].apply(preprocess)

# Feature extraction
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(df["email"])
y = df["label"]

# Train model
model = MultinomialNB()
model.fit(X, y)

# Prediction function
def predict_email(text):
    """Predict whether an email is spam and return helpful metrics.

    Returns:
        tuple: (result, prob, acc, cm)
            result (int): 1 if spam, 0 otherwise
            prob (float): predicted probability of spam
            acc (float): model accuracy on training data
            cm (ndarray): confusion matrix on training data
    """
    # preprocess the input
    processed = preprocess(text)
    vectorized = vectorizer.transform([processed])

    # get prediction label and convert to numeric
    prediction_label = model.predict(vectorized)[0]
    result = 1 if prediction_label == "spam" else 0

    # probability of spam class
    prob = 0.0
    if hasattr(model, "predict_proba"):
        probs = model.predict_proba(vectorized)[0]
        try:
            spam_index = list(model.classes_).index("spam")
        except ValueError:
            spam_index = 0
        prob = probs[spam_index]

    # metrics on training set
    from sklearn.metrics import confusion_matrix
    acc = model.score(X, y)
    cm = confusion_matrix(y, model.predict(X), labels=["spam", "not spam"])

    return result, prob, acc, cm