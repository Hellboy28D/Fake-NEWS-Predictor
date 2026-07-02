Fake News Predictor

A machine learning project that detects whether a news article is likely to be real or fake using Natural Language Processing (NLP) techniques and a classification model trained on the WELFake dataset.

Project Overview

With the rapid growth of online media, misinformation and fake news can spread quickly across platforms. This project uses text preprocessing and machine learning techniques to analyze news content and classify it as real or fake.

The pipeline includes:

* Text preprocessing and cleaning
* Stopword removal
* Stemming using NLTK
* Feature extraction using TF-IDF
* Model training with Logistic Regression
* Prediction on new input data

⸻

Tech Stack

* Python
* Pandas
* NumPy
* NLTK
* Scikit-learn
* TF-IDF Vectorizer
* Logistic Regression

⸻

Dataset

This project uses the WELFake Dataset, which contains labeled news articles for fake-news classification.

Dataset includes:

* News title
* News text/content
* Labels (Real / Fake)

⸻

Project Structure

Fake-News-Predictor/
│
├── src/
│   ├── preprocess.py
│   ├── train.py
│   ├── predict.py
│   └── utils.py
│
├── WELFake_Dataset.csv
├── README.md
└── .gitignore

⸻

Features

✔ Data preprocessing and cleaning
✔ Missing value handling
✔ Text normalization
✔ Stemming and stopword removal
✔ TF-IDF feature extraction
✔ Machine learning model training
✔ Fake news prediction system

⸻

Installation

Clone the repository:

git clone https://github.com/Hellboy28D/Fake-NEWS-Predictor.git
cd Fake-NEWS-Predictor

Install dependencies:

pip install -r requirements.txt

⸻

Run the Project

Train the model:

python src/train.py

Run prediction:

python src/predict.py

⸻

Model Workflow

1. Load dataset
2. Clean and preprocess text
3. Remove stopwords
4. Apply stemming
5. Convert text into TF-IDF vectors
6. Split data into training and testing sets
7. Train Logistic Regression model
8. Generate predictions

⸻

Future Improvements

* Add a web interface using Flask or Streamlit
* Save and load trained models using Pickle
* Compare multiple ML algorithms
* Add deep learning approaches
* Deploy the project online

⸻

Author

Divakr Daya

GitHub:
https://github.com/Hellboy28D

⸻

If you found this project useful, consider giving it a star.
