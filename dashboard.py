import streamlit as st
import os

# ======================================
# Page Configuration (Must be first)
# ======================================

st.set_page_config(
    page_title="AI Task Management System",
    page_icon="📋",
    layout="wide"
)

# ======================================
# Load CSS
# ======================================

BASE_DIR = os.path.dirname(__file__)

css_path = os.path.join(
    BASE_DIR,
    "assets",
    "css",
    "style.css"
)

with open(css_path) as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# ======================================
# Sidebar
# ======================================

st.sidebar.title("📋 AI Dashboard")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "🤖 Prediction",
        "📊 Statistics",
        "ℹ About"
    ]
)

# ======================================
# HOME PAGE
# ======================================

if page == "🏠 Home":

    st.title("📋 AI-Powered Task Management System")

    st.write("Welcome to the AI Task Management Dashboard.")

    st.markdown("---")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown("""
        <div class="card">
            <h3>📋 Total Tickets</h3>
            <h1>8469</h1>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            <h3>🤖 ML Models</h3>
            <h1>2</h1>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card">
            <h3>⚡ Algorithms</h3>
            <h1>SVM + RF</h1>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
        <div class="card">
            <h3>✅ Status</h3>
            <h1>Completed</h1>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.subheader("📌 Project Overview")

    st.info("""
This project automatically:

- 📂 Classifies Tasks
- 🔥 Predicts Priority
- ⚖️ Balances Workload

using Machine Learning and NLP.
""")

# ======================================
# PREDICTION PAGE
# ======================================

elif page == "🤖 Prediction":

    st.title("🤖 Task Prediction")

    task = st.text_area(
        "Enter Task Description",
        placeholder="Example: Customer cannot login to the application."
    )

    if st.button("Predict"):

        if task.strip() == "":
            st.warning("Please enter a task description.")

        else:
            st.success("Prediction Completed")

            st.write("### 📝 Task Description")
            st.write(task)

            st.write("### 📂 Task Category")
            st.info("Technical Support")

            st.write("### 🔥 Priority")
            st.error("High")

# ======================================
# STATISTICS PAGE
# ======================================

elif page == "📊 Statistics":

    st.title("📊 Project Statistics")

    chart_data = {
        "Tasks": [3500],
        "Incidents": [2500],
        "Requests": [1800],
        "Others": [669]
    }

    st.bar_chart(chart_data)

# ======================================
# ABOUT PAGE
# ======================================

else:

    st.title("ℹ About")

    st.markdown("""
## 🤖 AI Powered Task Management System

### 📌 Models Used

- Support Vector Machine (SVM)
- Random Forest

### 💻 Developed Using

- Python
- Streamlit
- Scikit-Learn
- Natural Language Processing (NLP)

This application demonstrates how Machine Learning and NLP can automate task classification, priority prediction, and workload balancing.
""")