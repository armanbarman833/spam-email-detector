# 📧 AI-Powered Spam Email Detector

An end-to-end Natural Language Processing (NLP) project that automatically classifies emails as **Spam** or **Not Spam** using Machine Learning.

Built with **Python**, **TF-IDF Vectorization**, **Random Forest Classifier**, and an interactive **Streamlit** web application.

---

## 🚀 Project Overview

Spam emails are one of the most common cybersecurity threats on the internet. This project uses Natural Language Processing (NLP) techniques to analyze email content and determine whether a message is legitimate or potentially harmful.

The model is trained on a labeled email dataset and can identify suspicious patterns commonly found in spam messages such as promotional scams, lottery frauds, phishing attempts, and misleading advertisements.

---

## ✨ Key Features

✅ Spam vs Ham (Not Spam) Classification

✅ Text Preprocessing and Cleaning

✅ TF-IDF Feature Extraction

✅ Random Forest Machine Learning Model

✅ Interactive Streamlit User Interface

✅ Real-Time Email Prediction

✅ Celebration Animation for Genuine Emails

✅ Easy Deployment on Streamlit Cloud

---

## 🛠️ Tech Stack

| Technology    | Purpose              |
| ------------- | -------------------- |
| Python        | Programming Language |
| Pandas        | Data Processing      |
| Scikit-Learn  | Machine Learning     |
| TF-IDF        | Text Vectorization   |
| Random Forest | Classification Model |
| Streamlit     | Web Application      |

---

## 📂 Project Structure

spam-email-detector/

├── app.py

├── train.py

├── email.csv

├── model.pkl

├── vectorizer.pkl

├── requirements.txt

├── README.md

└── screenshots/

---

## ⚙️ How It Works

1. User enters an email/message.
2. Text is transformed using TF-IDF Vectorization.
3. The trained Random Forest model analyzes the message.
4. The application predicts:

   * 🚨 Spam Email
   * ✅ Genuine Email

---

## 📊 Machine Learning Pipeline

Email Text

⬇

Text Cleaning

⬇

TF-IDF Vectorization

⬇

Random Forest Classifier

⬇

Spam / Not Spam Prediction

---

## ▶️ Installation

### Clone Repository

git clone YOUR_GITHUB_REPOSITORY_LINK

cd spam-email-detector

### Install Dependencies

pip install -r requirements.txt

### Train Model

python train.py

### Run Application

python -m streamlit run app.py

---

## 📸 Application Screenshots

### Home Page

![Home Page](homepage.png)

### Spam Detection

![Spam Detection](result.png)

---

## 🎯 Future Enhancements

* Logistic Regression Comparison
* Naive Bayes Comparison
* Deep Learning (LSTM)
* Transformer Models (BERT)
* Email Attachment Analysis
* Phishing URL Detection
* Cloud Deployment with CI/CD

---

## 👨‍💻 Author

**Arman Barman**

Aspiring AI Engineer | Machine Learning Enthusiast | NLP Learner

---

## ⭐ Support

If you found this project useful, consider giving it a star ⭐ on GitHub.
