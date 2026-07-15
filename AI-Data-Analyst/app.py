"""
AI Data Analyst Chatbot — Main Application
A premium AI-powered data analysis platform built with Streamlit.
"""
import streamlit as st
from config import APP_NAME, APP_ICON, APP_VERSION
from styles import inject_premium_css, section_header
from utils import init_session_state
from authentication import AuthManager
from dashboard import show_dashboard


# ── Page Configuration ────────────────────────────────────────────────
st.set_page_config(
    page_title=f"{APP_NAME} | AI-Powered Analytics",
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Initialize Session ────────────────────────────────────────────────
init_session_state()

# ── Inject Premium CSS ────────────────────────────────────────────────
inject_premium_css()


# ═══════════════════════════════════════════════════════════════════════
#  SIDEBAR
# ═══════════════════════════════════════════════════════════════════════
def render_sidebar():
    """Render the sidebar with navigation and user info."""
    with st.sidebar:
        # Logo & Branding
        st.markdown(f"""
        <div style="text-align:center; padding:16px 0;">
            <div style="font-size:2.5rem;">{APP_ICON}</div>
            <h2 style="margin:4px 0; background:linear-gradient(135deg,#6C63FF,#00D4AA);
                -webkit-background-clip:text; -webkit-text-fill-color:transparent;">
                {APP_NAME}
            </h2>
            <p style="font-size:0.75rem; color:#A0A0C0;">v{APP_VERSION} • Premium Edition</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")

        # Theme Toggle
        dark = st.toggle("🌙 Dark Mode", value=st.session_state.dark_mode, key="theme_toggle")
        if dark != st.session_state.dark_mode:
            st.session_state.dark_mode = dark
            st.rerun()

        if st.session_state.authenticated:
            # User Info
            st.markdown(f"""
            <div class="premium-card" style="text-align:center; padding:12px;">
                <div style="font-size:1.5rem;">{st.session_state.get('user_pic', '🧑‍💻')}</div>
                <p style="font-weight:600; margin:4px 0;">
                    {st.session_state.get('user_fullname', st.session_state.username)}</p>
                <p style="font-size:0.8rem; color:#A0A0C0;">@{st.session_state.username}</p>
            </div>
            """, unsafe_allow_html=True)

            # Navigation
            st.markdown("### 🧭 Navigation")
            pages = ["Dashboard", "Profile"]
            page = st.radio("Go to", pages, key="nav_radio",
                            index=0 if st.session_state.current_page == "Dashboard" else 1,
                            label_visibility="collapsed")
            st.session_state.current_page = page

            # Notifications
            unread = sum(1 for n in st.session_state.notifications if not n.get("read"))
            if unread > 0:
                st.markdown(f"### 🔔 Notifications ({unread})")
                for notif in st.session_state.notifications[-5:]:
                    icon = {"success": "✅", "info": "ℹ️", "warning": "⚠️"}.get(notif["type"], "📌")
                    st.markdown(f"""
                    <div class="notification">
                        {icon} {notif['message']}
                        <span style="font-size:0.7rem; color:#A0A0C0;"> {notif['time']}</span>
                    </div>
                    """, unsafe_allow_html=True)

            # Recent Datasets
            if st.session_state.datasets_history:
                st.markdown("### 📂 Recent Datasets")
                for ds in st.session_state.datasets_history[-3:]:
                    st.markdown(f"""
                    <div class="notification">
                        📊 {ds['name']}<br>
                        <span style="font-size:0.75rem; color:#A0A0C0;">
                            {ds['rows']:,} rows × {ds['cols']} cols</span>
                    </div>
                    """, unsafe_allow_html=True)

            st.markdown("---")
            if st.button("🚪 Logout", use_container_width=True, key="btn_logout"):
                AuthManager.logout()
                st.rerun()

        else:
            # Auth Navigation
            st.markdown("### 🔐 Account")
            auth_pages = ["Login", "Register", "Forgot Password"]
            auth_idx = 0
            if st.session_state.current_page == "Register":
                auth_idx = 1
            elif st.session_state.current_page == "Forgot Password":
                auth_idx = 2
            auth_page = st.radio("", auth_pages, index=auth_idx,
                                 key="auth_nav", label_visibility="collapsed")
            st.session_state.current_page = auth_page


# ═══════════════════════════════════════════════════════════════════════
#  MAIN ROUTING
# ═══════════════════════════════════════════════════════════════════════
def main():
    """Main application router."""
    render_sidebar()

    if not st.session_state.authenticated:
        # Auth pages
        page = st.session_state.current_page
        if page == "Login":
            AuthManager.login()
        elif page == "Register":
            AuthManager.register()
        elif page == "Forgot Password":
            AuthManager.forgot_password()
        else:
            AuthManager.login()
    else:
        # Authenticated pages
        page = st.session_state.current_page
        if page == "Profile":
            AuthManager.profile()
        else:
            show_dashboard()


if __name__ == "__main__":
    main()
