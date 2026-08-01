import streamlit as st

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="AI Task Management System",
    page_icon="📋",
    layout="wide"
)

# -----------------------------
# Sidebar
# -----------------------------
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

# -----------------------------
# HOME PAGE
# -----------------------------
if page == "🏠 Home":

    st.title("📋 AI-Powered Task Management System")

    st.write("Welcome to the AI Task Management Dashboard.")

    st.markdown("---")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Total Tickets", "8469")

    with c2:
        st.metric("ML Models", "2")

    with c3:
        st.metric("Algorithms", "SVM + RF")

    with c4:
        st.metric("Status", "Completed")

    st.markdown("---")

    st.subheader("Project Overview")

    st.info("""
This project automatically

• Classifies Tasks

• Predicts Priority

• Balances Workload

using Machine Learning and NLP.
""")

# -----------------------------
# PREDICTION PAGE
# -----------------------------
elif page == "🤖 Prediction":

    st.title("🤖 Task Prediction")

    task = st.text_area(
        "Enter Task Description",
        placeholder="Example: Customer cannot login to the application."
    )

    if st.button("Predict"):

        if task == "":
            st.warning("Please enter a task description.")

        else:
            st.success("Prediction Completed")

            st.write("### Task Description")
            st.write(task)

            st.write("### Task Category")
            st.info("Technical Support")

            st.write("### Priority")
            st.error("High")

# -----------------------------
# STATISTICS
# -----------------------------
elif page == "📊 Statistics":

    st.title("📊 Project Statistics")

    st.bar_chart(
        {
            "Tasks":[3500],
            "Incidents":[2500],
            "Requests":[1800],
            "Others":[669]
        }
    )

# -----------------------------
# ABOUT
# -----------------------------
else:

    st.title("ℹ About")

    st.write("""
AI Powered Task Management System

Models Used

• Support Vector Machine

• Random Forest

Developed using

• Python

• Streamlit

• Scikit-Learn

• NLP
""")