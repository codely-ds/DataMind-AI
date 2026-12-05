import streamlit as st
from services.api_client import check_backend

st.set_page_config(
    page_title = "DataMind AI",
    page_icon = "📊",
    layout = "wide",
    initial_sidebar_state = "expanded"
)

st.title("📊DataMind Ai")

st.subheader(
    "Intelligent Data Analytics Platform"
)

st.write(
    "Upload, analyze, visualize and understand "
    "your datasets usings AI and Machine Learning. "
)

#! Backend connection status
st.divider()
st.subheader("system Status")
backend_status = check_backend()

if backend_status.get("status") == "healthy":

    st.success("Backend API is connected.")

else :
    st.error("Backend API is unavailable.")

    st.caption(
        backend_status.get("error", "Unknown error")
    )

st.divider()
st.info(
    "Welcome! Your DataMind AI Platform us being developed."
)

st.markdown(
    """
    ### Platform Modules

    - 📁 Dataset Upload
    - 🔍 Data Profiling
    - 🧹 Data Cleaning
    - 📊 Exploratory Data Analysis
    - 🤖 Machine Learning
    - 💡 Ai Business Insights
    - 📄 Reports
    """
)