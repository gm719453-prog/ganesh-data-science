# 🧠 AI Data Analyst Chatbot

A production-ready, AI-powered data analyst platform built with Python, Streamlit, and Google Gemini. Upload any CSV or Excel file and let AI transform your data into actionable intelligence.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square)
![Streamlit](https://img.shields.io/badge/Streamlit-1.30+-red?style=flat-square)
![AI](https://img.shields.io/badge/AI-Gemini-orange?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

## ✨ Features

### 🔐 Authentication
- User registration with email verification
- Secure login with hashed passwords
- Forgot password / reset functionality
- User profile page
- Session management

### 📊 Smart Dashboard
- Premium SaaS-style interface with glassmorphism design
- KPI cards with animated gradients
- Dark / Light mode toggle
- Sidebar navigation with notifications
- Recent datasets history

### 🧹 Auto Data Processing
- Automatic duplicate removal
- Null value detection and smart filling (median/mode)
- Data type optimization
- Column cleaning and standardization
- Complete data quality report with cleaning log

### 📈 Exploratory Data Analysis
- Statistical summary for all columns
- Correlation heatmap
- Distribution analysis
- Outlier detection (IQR method)
- Missing values visualization
- AI-generated insights

### 🤖 AI Chatbot
- Natural language Q&A powered by Google Gemini
- ChatGPT-style chat interface
- Suggested prompts
- Chat history with copy/download
- Rule-based fallback when no API key is set

### 📉 Visualization Studio
- 8+ interactive chart types (Bar, Line, Pie, Histogram, Scatter, Box, Heatmap, Area)
- Plotly-powered with dark theme
- Column selectors for custom charts

### 🧪 Machine Learning Lab
- 5 ML models: Linear Regression, Logistic Regression, Decision Tree, Random Forest, K-Means
- Auto data preparation (encoding, scaling, splitting)
- Model metrics dashboard
- Feature importance charts
- Prediction vs Actual comparison

### 📄 Report Center
- PDF reports with professional styling (ReportLab)
- Excel reports with multiple sheets
- Cleaned dataset export (CSV)
- Download buttons for all exports

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd AI-Data-Analyst
```

### 2. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate    # Windows
source venv/bin/activate # Linux/Mac
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables
Create a `.env` file in the project root:
```
GEMINI_API_KEY=your_google_gemini_api_key_here
```

> **Note:** The app works without an API key using the built-in rule-based engine.
> For full AI capabilities, get a free key from [Google AI Studio](https://aistudio.google.com/).

### 5. Run the Application
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`.

## 📁 Project Structure

```
AI-Data-Analyst/
├── app.py                # Main entry point with routing
├── config.py             # Configuration and constants
├── styles.py             # Premium CSS and UI components
├── utils.py              # Utility functions and helpers
├── authentication.py     # User auth (SQLite backend)
├── preprocessing.py      # Data cleaning pipeline
├── visualization.py      # Plotly chart generators
├── chatbot.py            # Gemini AI chatbot
├── ml_engine.py          # Machine learning module
├── dashboard.py          # Dashboard with all tabs
├── reports.py            # PDF/Excel report generation
├── requirements.txt      # Python dependencies
├── .env                  # API keys (create this)
├── assets/               # Static assets
├── data/                 # Uploaded datasets
├── reports/              # Generated reports
└── charts/               # Exported charts
```

## 🎨 Design

- **Glassmorphism** — Frosted glass cards with backdrop blur
- **Dark/Light Mode** — Full theme switching
- **Gradient Accents** — Animated gradient text and backgrounds
- **Smooth Animations** — Fade-in, slide, float, and pulse effects
- **Inter Font** — Premium typography via Google Fonts
- **Responsive Layout** — Works on all screen sizes

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.10+ | Core language |
| Streamlit | Web framework |
| Pandas / NumPy | Data manipulation |
| Plotly | Interactive charts |
| Scikit-learn | Machine learning |
| LangChain | AI framework |
| Google Gemini | LLM for chatbot |
| SQLite | User authentication |
| ReportLab | PDF generation |
| OpenPyXL | Excel handling |

## 📝 License

MIT License — feel free to use for your projects.

---

**Built with ❤️ for AI & Data Science students**
