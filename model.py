import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

class EmailClassifier:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(stop_words='english')
        self.model = MultinomialNB()

    def train(self, X, y):
        X_vec = self.vectorizer.fit_transform(X)
        self.model.fit(X_vec, y)

    def predict(self, text):
        text_vec = self.vectorizer.transform([text])
        return self.model.predict(text_vec)[0]

    def save(self):
        with open("classifier.pkl", "wb") as f:
            pickle.dump((self.vectorizer, self.model), f)

    def load(self):
        with open("classifier.pkl", "rb") as f:
            self.vectorizer, self.model = pickle.load(f)