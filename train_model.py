import pandas as pd
from model import EmailClassifier

# Load RAW Enron dataset
data = pd.read_csv("dataset/spam_ham_dataset.csv")

# Rename for clarity
data = data.rename(columns={'message': 'raw_email'})

# Remove missing emails
data = data.dropna(subset=['raw_email'])

# Function to extract email body (after headers)
def extract_body(email):
    if '\n\n' in email:
        return email.split('\n\n', 1)[1]
    return email

data['text'] = data['raw_email'].apply(extract_body)

# Keyword lists
spam_keywords = [
    'free', 'win', 'winner', 'cash',
    'prize', 'lottery', 'offer'
]

important_keywords = [
    'meeting', 'project', 'deadline',
    'invoice', 'schedule', 'report'
]

# Auto-label function
def auto_label(text):
    text = text.lower()
    for word in spam_keywords:
        if word in text:
            return 'Spam'
    for word in important_keywords:
        if word in text:
            return 'Important'
    return 'Normal'

data['label'] = data['text'].apply(auto_label)

X = data['text']
y = data['label']

classifier = EmailClassifier()
classifier.train(X, y)
classifier.save()

print("✅ Model trained successfully using RAW Enron emails (body extracted)")