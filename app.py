import streamlit as st
import pickle
import nltk
import string
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

ps = PorterStemmer()

def transform_text(text):
    text = text.lower()
    text = nltk.word_tokenize(text)

    y = []
    for i in text:
        if i.isalnum():
            y.append(i)

    text = y[:]
    y.clear()

    for i in text:
        if i not in stopwords.words('english') and i not in string.punctuation:
            y.append(i)

    text = y[:]
    y.clear()

    for i in text:
        y.append(ps.stem(i))

    return " ".join(y)

tfidf = pickle.load(open('vectorizer.pkl','rb'))
model = pickle.load(open('model.pkl','rb'))
st.title("Email/sms spam detection")
input_sms = st.text_area("Enter Your Message")

if st.button("Predict"):

    # step 1 preprocessing
    transformed_sms = transform_text(input_sms)

    # step 2 vectorize
    vector_input = tfidf.transform([transformed_sms])

    # step 3 predict
    result = model.predict(vector_input)[0]

    # step 4 display
    if result == 1:
        st.header("Spam Detected")
    else:
        st.header("Not Spam")