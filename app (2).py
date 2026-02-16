import streamlit as st
import nltk
import pandas as pd
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Download nltk data
nltk.download('punkt')
nltk.download('stopwords')

# ---------------- NLP MODEL ---------------- #

# Training Dataset
data = {
    "text": [
        "I love programming and machine learning",
        "I enjoy analytics and statistics",
        "I hate coding and maths",
        "I like AI and solving problems"
    ],
    "label": ["Suitable", "Suitable", "Not Suitable", "Suitable"]
}

df = pd.DataFrame(data)

# Text Preprocessing
def preprocess(text):
    tokens = word_tokenize(text.lower())
    tokens = [w for w in tokens if w.isalnum() and w not in stopwords.words('english')]
    return " ".join(tokens)

df["clean"] = df["text"].apply(preprocess)

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(df["clean"])
y = df["label"]

model = MultinomialNB()
model.fit(X, y)

# Career Prediction Function
def predict_career(text):
    text = preprocess(text)
    vec = vectorizer.transform([text])
    return model.predict(vec)[0]

# ---------------- CHATBOT QUESTIONS ---------------- #

questions = [
    "Why do you want to become a Data Scientist?",
    "What programming or technical skills do you have?",
    "What challenges do you face while learning Data Science?",
    "Which domain interests you most? (AI, NLP, Analytics, etc.)"
]

# ---------------- STREAMLIT UI ---------------- #

st.title("🤖 Data Science Career Guidance Chatbot")

if "step" not in st.session_state:
    st.session_state.step = 0
    st.session_state.answers = []

if st.session_state.step < len(questions):

    user_input = st.text_input(questions[st.session_state.step])

    if st.button("Submit Answer"):
        if user_input:
            st.session_state.answers.append(user_input)
            st.session_state.step += 1
            st.rerun()

else:
    st.success("Thank you for completing questionnaire!")

    combined_text = " ".join(st.session_state.answers)

    result = predict_career(combined_text)

    st.subheader("Career Prediction")

    if result == "Suitable":
        st.success("✅ You have strong potential for Data Science!")
        st.write("Suggested Focus: Machine Learning, Python, Statistics")
    else:
        st.warning("⚠️ You may need to strengthen fundamentals.")
        st.write("Suggested Focus: Programming Basics, Mathematics")
