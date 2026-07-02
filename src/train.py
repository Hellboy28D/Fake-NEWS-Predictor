from utils import *
from preprocess import *

# Separate data and labels
X = news_dataset['content'].values
Y = news_dataset['label'].values

# Convert text to numerical features
vectoriser = TfidfVectorizer()
X = vectoriser.fit_transform(X)

# Split data
X_train, X_test, Y_train, Y_test = train_test_split(
    X,
    Y,
    test_size=0.2,
    stratify=Y,
    random_state=2
)

# Train model
model = LogisticRegression()
model.fit(X_train, Y_train)

# Training accuracy
X_train_prediction = model.predict(X_train)
training_data_accuracy = accuracy_score(Y_train, X_train_prediction)

print("Accuracy score on training data:", training_data_accuracy)

# Testing accuracy
X_test_prediction = model.predict(X_test)
testing_data_accuracy = accuracy_score( Y_test, X_test_prediction)

print("Accuracy score on testing data:", testing_data_accuracy)