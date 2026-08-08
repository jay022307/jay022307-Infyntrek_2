# 📋 AI-Powered Task Management System

## 📌 Project Overview

The **AI-Powered Task Management System** is a Machine Learning and NLP-based application that automatically classifies tasks, predicts their priority, and assists in workload management. The project includes an interactive Streamlit dashboard for visualizing project information and making predictions.

---

## 🚀 Features

* 📝 Automatic Task Classification using Support Vector Machine (SVM)
* ⚡ Task Priority Prediction using Random Forest
* 📊 Interactive Streamlit Dashboard
* 🧹 Data Preprocessing and NLP
* 📈 Model Performance Evaluation
* 💾 Saved Machine Learning Models (.pkl)
* 📂 Clean Project Structure

---

## 🛠️ Technologies Used

* Python
* Streamlit
* Pandas
* NumPy
* Scikit-learn
* Joblib
* Matplotlib
* Plotly
* NLTK

---

## 📂 Project Structure

```text
AI_Task_Management_System/
│
├── data/
├── models/
│   ├── task_classifier.pkl
│   └── priority_model.pkl
│
├── scripts/
│   ├── preprocess.py
│   ├── task_classification.py
│   ├── priority_prediction.py
│   ├── workload_balancing.py
│   └── gridsearch_rf.py
│
├── dashboard.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🤖 Machine Learning Models

### Task Classification

* Algorithm: Support Vector Machine (SVM)
* Input: Task Description
* Output: Task Category

### Priority Prediction

* Algorithm: Random Forest
* Input: Task Description
* Output: Priority Level (Low, Medium, High, Critical)

---

## 📊 Dashboard

The Streamlit dashboard provides:

* Project overview
* Dataset summary
* Model information
* Interactive task prediction
* Project statistics
* User-friendly interface

Run the dashboard using:

```bash
streamlit run dashboard.py
```

---

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/jay022307/Infyntrek_2.git
```

Move into the project folder:

```bash
cd Infyntrek_2
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run dashboard.py
```

---

## 📈 Workflow

1. Collect Dataset
2. Data Cleaning & NLP Preprocessing
3. Feature Extraction (TF-IDF)
4. Train SVM for Task Classification
5. Train Random Forest for Priority Prediction
6. Save Models (.pkl)
7. Deploy Interactive Streamlit Dashboard

---

## 📌 Future Improvements

* User Authentication
* Real-time Task Assignment
* Email Notifications
* Deep Learning-based Task Classification
* Cloud Deployment (AWS/Azure)
* Database Integration
---

## ⭐ Acknowledgements

This project was developed as part of an AI and Machine Learning learning project to demonstrate Natural Language Processing, Machine Learning model development, and interactive dashboard creation using Streamlit.
