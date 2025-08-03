from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

# Load the trained model and vectorizer
with open('phishing_model.pkl', 'rb') as model_file:
    model = pickle.load(model_file)

with open('vectorizer.pkl', 'rb') as vectorizer_file:
    vectorizer = pickle.load(vectorizer_file)

# Homepage (shows form)
@app.route('/')
def home():
    return render_template('index.html')

# Prediction route
@app.route('/predict', methods=['POST'])
def predict():
    url = request.form['url']
    input_data = [url]
    input_vector = vectorizer.transform(input_data)
    prediction = model.predict(input_vector)

    result = '🟢 Safe Website' if prediction[0] == 0 else '🔴 Phishing Website'
    return render_template('result.html', url=url, result=result)

# About Page
@app.route('/about')
def about():
    return render_template('about.html')

# Contact Us Page
@app.route('/contact')
def contact():
    return render_template('contact.html')

# Awareness Instructions Page
@app.route('/instructions')
def instructions():
    return render_template('instructions.html')

# Run app
if __name__ == '__main__':
    app.run(debug=True)