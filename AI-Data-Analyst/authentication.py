"""
Authentication module for AI Data Analyst Chatbot.
Handles user registration, login, forgot password, profile, and logout.
Uses SQLite for user persistence.
"""
import hashlib
import sqlite3
import streamlit as st
from datetime import datetime
from config import DB_PATH
from styles import section_header


class AuthManager:
    """Manages user authentication with SQLite backend."""

    @staticmethod
    def _get_connection():
        conn = sqlite3.connect(DB_PATH)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                username TEXT PRIMARY KEY,
                password TEXT NOT NULL,
                email TEXT NOT NULL,
                full_name TEXT DEFAULT '',
                created_at TEXT DEFAULT '',
                last_login TEXT DEFAULT '',
                profile_pic TEXT DEFAULT '🧑‍💻'
            )
        """)
        return conn

    @staticmethod
    def hash_password(password: str) -> str:
        return hashlib.sha256(password.encode()).hexdigest()

    @classmethod
    def register(cls):
        st.markdown(section_header("🚀 Create Your Account"), unsafe_allow_html=True)
        st.markdown('<div class="premium-card">', unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            full_name = st.text_input("Full Name", key="reg_name", placeholder="John Doe")
            username = st.text_input("Username", key="reg_user", placeholder="johndoe")
        with col2:
            email = st.text_input("Email", key="reg_email", placeholder="john@email.com")
            password = st.text_input("Password", type="password", key="reg_pass")

        confirm = st.text_input("Confirm Password", type="password", key="reg_confirm")

        if st.button("🚀 Create Account", use_container_width=True, key="btn_register"):
            if not all([username, email, password, full_name]):
                st.error("⚠️ Please fill in all fields.")
                return
            if password != confirm:
                st.error("⚠️ Passwords do not match.")
                return
            if len(password) < 6:
                st.error("⚠️ Password must be at least 6 characters.")
                return

            conn = cls._get_connection()
            try:
                conn.execute(
                    "INSERT INTO users (username, password, email, full_name, created_at) VALUES (?, ?, ?, ?, ?)",
                    (username, cls.hash_password(password), email, full_name, datetime.now().isoformat()),
                )
                conn.commit()
                st.success("✅ Account created successfully! Please login.")
                st.balloons()
            except sqlite3.IntegrityError:
                st.error("⚠️ Username already exists.")
            finally:
                conn.close()

        st.markdown('</div>', unsafe_allow_html=True)

    @classmethod
    def login(cls):
        st.markdown(section_header("🔐 Welcome Back"), unsafe_allow_html=True)
        st.markdown('<div class="premium-card">', unsafe_allow_html=True)

        username = st.text_input("Username", key="login_user", placeholder="Enter your username")
        password = st.text_input("Password", type="password", key="login_pass", placeholder="Enter your password")

        col1, col2 = st.columns(2)
        with col1:
            login_clicked = st.button("🔐 Login", use_container_width=True, key="btn_login")
        with col2:
            if st.button("🔑 Forgot Password?", use_container_width=True, key="btn_forgot"):
                st.session_state.current_page = "Forgot Password"
                st.rerun()

        if login_clicked:
            if not username or not password:
                st.error("⚠️ Please enter your credentials.")
                return
            conn = cls._get_connection()
            cursor = conn.execute(
                "SELECT password, email, full_name, profile_pic FROM users WHERE username = ?",
                (username,),
            )
            row = cursor.fetchone()
            if row and row[0] == cls.hash_password(password):
                conn.execute("UPDATE users SET last_login = ? WHERE username = ?",
                             (datetime.now().isoformat(), username))
                conn.commit()
                st.session_state.authenticated = True
                st.session_state.username = username
                st.session_state.user_email = row[1] or ""
                st.session_state.user_fullname = row[2] or username
                st.session_state.user_pic = row[3] or "🧑‍💻"
                st.session_state.current_page = "Dashboard"
                st.success(f"✅ Welcome back, {row[2] or username}!")
                conn.close()
                st.rerun()
            else:
                st.error("❌ Invalid username or password.")
            conn.close()

        st.markdown('</div>', unsafe_allow_html=True)

    @classmethod
    def forgot_password(cls):
        st.markdown(section_header("🔑 Reset Password"), unsafe_allow_html=True)
        st.markdown('<div class="premium-card">', unsafe_allow_html=True)

        username = st.text_input("Username", key="forgot_user")
        email = st.text_input("Email", key="forgot_email")
        new_password = st.text_input("New Password", type="password", key="forgot_new")
        confirm = st.text_input("Confirm New Password", type="password", key="forgot_confirm")

        if st.button("🔄 Reset Password", use_container_width=True, key="btn_reset"):
            if not all([username, email, new_password]):
                st.error("⚠️ Please fill in all fields.")
                return
            if new_password != confirm:
                st.error("⚠️ Passwords do not match.")
                return

            conn = cls._get_connection()
            cursor = conn.execute(
                "SELECT email FROM users WHERE username = ?", (username,)
            )
            row = cursor.fetchone()
            if row and row[0] == email:
                conn.execute(
                    "UPDATE users SET password = ? WHERE username = ?",
                    (cls.hash_password(new_password), username),
                )
                conn.commit()
                st.success("✅ Password reset successfully! Please login.")
            else:
                st.error("❌ Username and email do not match.")
            conn.close()

        st.markdown('</div>', unsafe_allow_html=True)

    @classmethod
    def profile(cls):
        st.markdown(section_header("👤 Your Profile"), unsafe_allow_html=True)

        conn = cls._get_connection()
        cursor = conn.execute(
            "SELECT username, email, full_name, created_at, last_login, profile_pic FROM users WHERE username = ?",
            (st.session_state.username,),
        )
        row = cursor.fetchone()
        conn.close()

        if not row:
            st.error("User not found.")
            return

        col1, col2 = st.columns([1, 2])
        with col1:
            st.markdown(f"""
            <div class="premium-card" style="text-align:center;">
                <div style="font-size:4rem;">{row[5] or '🧑‍💻'}</div>
                <h3 style="margin:8px 0 4px 0;">{row[2] or row[0]}</h3>
                <p style="color:#A0A0C0;font-size:0.9rem;">@{row[0]}</p>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="premium-card">
                <p><strong>📧 Email:</strong> {row[1]}</p>
                <p><strong>📅 Member Since:</strong> {row[3][:10] if row[3] else 'N/A'}</p>
                <p><strong>🕐 Last Login:</strong> {row[4][:19] if row[4] else 'N/A'}</p>
                <p><strong>📊 Datasets Analyzed:</strong> {len(st.session_state.get('datasets_history', []))}</p>
                <p><strong>💬 Questions Asked:</strong> {len(st.session_state.get('chat_history', []))}</p>
            </div>
            """, unsafe_allow_html=True)

    @staticmethod
    def logout():
        keys_to_clear = [
            "authenticated", "username", "user_email", "user_fullname",
            "uploaded_data", "cleaned_data", "chat_history", "dataset_name",
            "current_page", "analysis_results", "ml_results", "processing_log",
        ]
        for key in keys_to_clear:
            if key in st.session_state:
                del st.session_state[key]
