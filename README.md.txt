# Sentiment Classification Project

This project implements sentiment analysis using two models:
1. **SVM with SentenceTransformer embeddings**
2. **LSTM neural network**

A simple **Streamlit web app** is included to test the sentiment classifier interactively.

---

## 📁 Project Structure

project/
│── src/
│ ├── analyzer.py
│ ├── model_utils.py
│ └── ...
│
│── streamlit_app/
│ └── app.py
│
├── innovation_brief.pdf
├── requirements.txt
└── README.md


---
🚀 How to Run Locally

1️⃣ Install dependencies
bash
pip install -r requirements.txt

2️⃣ Run the Streamlit app
streamlit run streamlit_app/app.py
