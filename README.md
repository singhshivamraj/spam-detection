# Email/SMS Spam Detection

## 1. Project Overview

Email/SMS Spam Detection is a Machine Learning and Natural Language Processing (NLP) project that identifies whether a given text message is **Spam** or **Not Spam (Ham)**.

The main objective of this project is to classify unwanted, promotional, or suspicious messages automatically using a trained Machine Learning model.

This project uses Natural Language Processing techniques to clean and preprocess text messages, TF-IDF (Term Frequency-Inverse Document Frequency) to convert text into numerical features, and a Multinomial Naive Bayes classifier to predict whether a message is spam or not.

A simple and interactive web application is developed using Streamlit, allowing users to enter a message and instantly get a prediction.

## 2. Project Workflow

The project follows a complete Machine Learning pipeline:

1. Dataset Collection
2. Data Cleaning and Preprocessing
3. Exploratory Data Analysis (EDA)
4. Text Preprocessing using NLP
5. Text Vectorization using TF-IDF
6. Model Training
7. Model Evaluation
8. Saving the Trained Model and Vectorizer
9. Building a Web Application using Streamlit
10. Making Predictions on New Messages

## 3. Technologies and Libraries Used

- **Python:** Main programming language.
- **Jupyter Notebook:** Used for data preprocessing, experimentation, model training, and evaluation.
- **Pandas:** Used for loading and manipulating datasets.
- **NumPy:** Used for numerical operations.
- **NLTK:** Used for Natural Language Processing and text preprocessing.
- **Scikit-learn:** Used for TF-IDF vectorization, model training, and evaluation.
- **Multinomial Naive Bayes:** Machine Learning algorithm used for spam classification.
- **Pickle:** Used to save and load the trained model and TF-IDF vectorizer.
- **Streamlit:** Used to build the interactive web application.

## 4. Model Development (Jupyter Notebook)

The Machine Learning model was developed and trained in Jupyter Notebook.

### Step 1: Dataset Collection

A labelled dataset containing text messages and their corresponding categories (Spam or Ham) is used for training the model.

The dataset is used to teach the model the difference between spam and legitimate messages.

### Step 2: Data Cleaning and Preprocessing

Before training the model, the text data is cleaned to remove unnecessary information.

The preprocessing steps include:

- Converting text into lowercase.
- Removing unnecessary characters and punctuation.
- Tokenization: Splitting sentences into individual words.
- Removing stopwords: Removing commonly used words that provide limited information for classification.
- Stemming: Reducing words to their root form using Porter Stemmer.

For example:

Original Text:

"Congratulations! You have WON a FREE prize. Click NOW!"

After Preprocessing:

"congratul won free prize click"

### Step 3: Text Vectorization using TF-IDF

Machine Learning algorithms cannot directly understand raw text.

Therefore, TF-IDF (Term Frequency-Inverse Document Frequency) is used to convert preprocessed text into numerical feature vectors.

TF-IDF gives importance to words based on their frequency in a message and how commonly they appear across the entire document collection.

This helps the model identify words that are useful for distinguishing spam messages from legitimate messages.

### Step 4: Model Training

After converting text into numerical vectors, a Multinomial Naive Bayes classifier is trained using the transformed training data.

Multinomial Naive Bayes is commonly used for text classification problems because it works well with word-frequency-based features.

The trained model learns patterns associated with spam and legitimate messages.

### Step 5: Saving the Model

After training, the trained Machine Learning model and TF-IDF vectorizer are saved using Python's Pickle module.

Two files are created:

- `model.pkl` – Contains the trained Multinomial Naive Bayes model.
- `vectorizer.pkl` – Contains the fitted TF-IDF vectorizer.

These files allow the trained model to be reused in the Streamlit application without training it again every time.

## 5. Streamlit Web Application

After completing model training in Jupyter Notebook, the trained model and vectorizer are integrated into a Streamlit application.

The application is developed in `app.py`.

### Application Workflow

When a user enters an Email/SMS message and clicks the Predict button, the following steps take place:

**Step 1: Load the Saved Model**

The application loads the previously trained Machine Learning model and TF-IDF vectorizer using Pickle.

**Step 2: Text Preprocessing**

The entered message goes through the same preprocessing steps used during model training:

- Lowercase conversion.
- Tokenization.
- Removal of non-alphanumeric tokens.
- Stopword and punctuation removal.
- Stemming using Porter Stemmer.

**Step 3: Text Vectorization**

The cleaned message is converted into a numerical feature vector using the previously fitted TF-IDF vectorizer.

**Step 4: Prediction**

The transformed numerical vector is passed to the trained Multinomial Naive Bayes model.

The model predicts one of two classes:

- `1` – Spam
- `0` – Not Spam (Ham)

**Step 5: Display Result**

The prediction is displayed on the Streamlit interface.

- If the prediction is `1`, the application displays "Spam Detected".
- If the prediction is `0`, the application displays "Not Spam".

## 6. Project Structure

```text
spam-detection/
│
├── app.py              # Streamlit application
├── model.pkl           # Trained Machine Learning model
├── vectorizer.pkl      # Fitted TF-IDF vectorizer
├── README.md           # Project documentation
├── .gitignore          # Files excluded from Git
└── .venv/              # Python virtual environment (not uploaded)
```

The model training and experimentation were performed separately in Jupyter Notebook. The saved model and vectorizer are used by the Streamlit application.

## 7. Installation and Setup

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/singhshivamraj/spam-detection.git
```

### Step 2: Navigate to the Project Directory

```bash
cd spam-detection
```

### Step 3: Create a Virtual Environment (Optional)

```bash
python -m venv .venv
```

Activate the virtual environment:

**Windows:**

```bash
.venv\Scripts\activate
```

### Step 4: Install Required Libraries

```bash
pip install streamlit nltk scikit-learn
```

### Step 5: Download NLTK Resources

Open Python and run:

```python
import nltk

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
```

### Step 6: Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your default web browser.

## 8. Application Features

- Detects spam and legitimate Email/SMS messages.
- Uses NLP techniques for text preprocessing.
- Uses TF-IDF for numerical text representation.
- Uses Multinomial Naive Bayes for classification.
- Loads previously trained models using Pickle.
- Provides an interactive interface using Streamlit.
- Displays real-time predictions for user-entered messages.

## 9. Future Improvements

- Improve classification performance using additional training data.
- Experiment with other Machine Learning algorithms.
- Add model evaluation metrics such as Precision, Recall, F1-Score, and Confusion Matrix.
- Improve the user interface and overall user experience.
- Deploy the application for public access.

## 10. Author

**Shivam Singh**

GitHub: https://github.com/singhshivamraj

---

**If you find this project useful, feel free to explore the repository!**