from utils import *

news_dataset = pd.read_csv('WELFake_Dataset.csv')

print(news_dataset.shape)
print(news_dataset.head())

# Fill missing values
news_dataset = news_dataset.fillna('')

# Combine text and title
news_dataset['content'] = (
    news_dataset['text'] + ' ' + news_dataset['title']
)

# Initialize once
port_stem = PorterStemmer()
stop_words = set(stopwords.words('english'))

# Stemming function
def stemming(content):
    content = re.sub('[^a-zA-Z]', ' ', str(content))
    content = content.lower()
    content = content.split()

    content = [
        port_stem.stem(word)
        for word in content
        if word not in stop_words
    ]

    return ' '.join(content)

# Apply preprocessing
news_dataset['content'] = news_dataset['content'].apply(stemming)

# Features and labels
X = news_dataset['content']
Y = news_dataset['label']

print(X.head())
print(Y.head())