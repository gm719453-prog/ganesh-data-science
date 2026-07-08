import os
import streamlit as st
from dashboard import show_dashboard
from authentication import AuthManager
from chatbot import DataChatbot
from preprocessing import DataProcessor
from visualization import VizManager
from reports import ReportGenerator

st.set_page_config(page_title="AI Data Analyst", page_icon="🤖", layout="wide")

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if "username" not in st.session_state:
    st.session_state.username = ""

if "uploaded_data" not in st.session_state:
    st.session_state.uploaded_data = None

if "cleaned_data" not in st.session_state:
    st.session_state.cleaned_data = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "dataset_name" not in st.session_state:
    st.session_state.dataset_name = ""

st.title("AI Data Analyst Chatbot")

with st.sidebar:
    st.markdown("## Quick Access")
    pages = ["Login", "Register", "Dashboard"]
    page = st.radio("Navigation", pages)
    if st.session_state.authenticated:
        if st.button("Logout"):
            AuthManager.logout()
            st.experimental_rerun()

if page == "Login":
    AuthManager.login()
elif page == "Register":
    AuthManager.register()
else:
    if not st.session_state.authenticated:
        st.warning("Please login or register to access the dashboard.")
        st.stop()
    show_dashboard()
