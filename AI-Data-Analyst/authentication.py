import hashlib
import sqlite3
import streamlit as st
from pathlib import Path

DB_PATH = Path(__file__).parent / "users.db"

class AuthManager:
    @staticmethod
    def _get_connection():
        conn = sqlite3.connect(DB_PATH)
        conn.execute(
            "CREATE TABLE IF NOT EXISTS users (username TEXT PRIMARY KEY, password TEXT, email TEXT)"
        )
        return conn

    @staticmethod
    def hash_password(password: str) -> str:
        return hashlib.sha256(password.encode()).hexdigest()

    @classmethod
    def register(cls):
        st.header("Create Account")
        username = st.text_input("Username")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        confirm = st.text_input("Confirm Password", type="password")
        if st.button("Register"):
            if not username or not email or not password:
                st.error("Please fill in all fields.")
                return
            if password != confirm:
                st.error("Passwords do not match.")
                return
            conn = cls._get_connection()
            try:
                conn.execute(
                    "INSERT INTO users (username, password, email) VALUES (?, ?, ?)",
                    (username, cls.hash_password(password), email),
                )
                conn.commit()
                st.success("Account created successfully. Please login.")
            except sqlite3.IntegrityError:
                st.error("Username already exists.")
            finally:
                conn.close()

    @classmethod
    def login(cls):
        st.header("Login")
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.button("Login"):
            if not username or not password:
                st.error("Please enter your username and password.")
                return
            conn = cls._get_connection()
            cursor = conn.execute(
                "SELECT password FROM users WHERE username = ?", (username,)
            )
            row = cursor.fetchone()
            conn.close()
            if row and row[0] == cls.hash_password(password):
                st.session_state.authenticated = True
                st.session_state.username = username
                st.success("Logged in successfully.")
                st.experimental_rerun()
            else:
                st.error("Invalid username or password.")

    @staticmethod
    def logout():
        st.session_state.authenticated = False
        st.session_state.username = ""
        st.session_state.uploaded_data = None
        st.session_state.cleaned_data = None
        st.session_state.chat_history = []
