import pandas as pd
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Step 1: Dataset
data = {
    'url': [
        'http://example.com/login',
        'https://secure.paypal.com',
        'http://192.168.0.1',
        'https://google.com',
        'http://bit.ly/123abc',
        'https://facebook.com/security',
        'http://malicious-site.com',
        'https://amazon.com/order',
        'http://free-money.ru',
        'https://youtube.com'
    ],
    'label': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0]  # 1 = Phishing, 0 = Safe
}

df = pd.DataFrame(data)

# Step 2: Vectorize
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df['url'])
y = df['label']

# Step 3: Train Model
model = LogisticRegression()
model.fit(X, y)

# Step 4: Save Model and Vectorizer
with open('phishing_model.pkl', 'wb') as model_file:
    pickle.dump(model, model_file)

with open('vectorizer.pkl', 'wb') as vec_file:
    pickle.dump(vectorizer, vec_file)

print("Model and vectorizer saved successfully.")