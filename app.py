import streamlit as st
import pickle

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

# Load TF-IDF vectorizer
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# Page settings
st.set_page_config(
    page_title="Spam Email Detector",
    page_icon="📧",
    layout="centered"
)

# Title
st.title("📧 Spam Email Detector")

st.write(
    "Enter an email/message below and check whether it is Spam or Not Spam."
)

# Text input
user_input = st.text_area(
    "Enter Email Text",
    height=200
)

# Button
if st.button("Check Email"):

    if user_input.strip() == "":
        st.warning("Please enter some text.")

    else:

        # Convert text into TF-IDF features
        transformed_text = vectorizer.transform([user_input])

        # Prediction
        prediction = model.predict(transformed_text)[0]

        if prediction == 1:
            st.error("🚨 Spam Email Detected")

        else:
            st.balloons()
            st.success("✅ Not Spam")

st.markdown("---")
st.write("Built with NLP + TF-IDF + Random Forest")