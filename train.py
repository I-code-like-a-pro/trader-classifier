"""Project 1 starter. See README.md for the tasks."""
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline

data = pd.read_csv(Path(__file__).with_name("data.csv")).drop_duplicates(subset="message")
#print(data)
#print(data["label"].value_counts().to_string(), "\n")

# The test set stays untouched until task 5.
train_x, test_x, train_y, test_y = train_test_split(
    data["message"], data["label"], test_size=0.2, random_state=42, stratify=data["label"]
)


def candidates():
    """Models to compare. The baseline always guesses one label."""
    return {
        "baseline": make_pipeline(CountVectorizer(), DummyClassifier(strategy="most_frequent")),
        "tfidf":make_pipeline(TfidfVectorizer(),LogisticRegression(max_iter=1000)),
        "count" : make_pipeline(CountVectorizer(), LogisticRegression(max_iter=1000))
        
    }


folds = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
for name, model in candidates().items():
    scores = cross_val_score(model, train_x, train_y, cv=folds, scoring="f1_macro")
    print(f"{name:20} macro F1 {scores.mean():.2f} +/- {scores.std():.2f}")

# TODO (task 4): confusion matrix and mistakes, using cross_val_predict on the training data
# TODO (task 5): fit your chosen model on train_x and score it once on test_x
