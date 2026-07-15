"""
Dashboard module for AI Data Analyst Chatbot.
Contains all dashboard tabs: Overview, EDA, Chatbot, Viz, ML, Reports.
"""
import time
import streamlit as st
import pandas as pd
import numpy as np
from preprocessing import DataProcessor
from visualization import VizManager
from reports import ReportGenerator
from chatbot import DataChatbot
from ml_engine import MLEngine
from styles import kpi_card, chat_bubble, section_header, badge
from config import SUGGESTED_PROMPTS, CHART_PALETTE, ML_MODELS
from utils import format_number, format_bytes, add_notification, get_dataframe_info


# ═══════════════════════════════════════════════════════════════════════
#  FILE UPLOAD HANDLER
# ═══════════════════════════════════════════════════════════════════════
def handle_file_upload():
    """Handle file upload in the sidebar."""
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📁 Upload Dataset")
    uploaded = st.sidebar.file_uploader(
        "Drop your CSV or Excel file",
        type=["csv", "xlsx", "xls"],
        key="file_uploader",
        help="Supports CSV and Excel files up to 200MB",
    )
    if uploaded is not None and uploaded.name != st.session_state.get("dataset_name", ""):
        with st.spinner("🔄 Processing your dataset..."):
            df = DataProcessor.load_file(uploaded)
            st.session_state.uploaded_data = df
            cleaned, log = DataProcessor.clean(df)
            st.session_state.cleaned_data = cleaned
            st.session_state.processing_log = log
            st.session_state.dataset_name = uploaded.name
            st.session_state.datasets_history.append({
                "name": uploaded.name,
                "rows": len(df),
                "cols": len(df.columns),
            })
            add_notification(f"Dataset '{uploaded.name}' loaded successfully!", "success")
        st.rerun()

    st.sidebar.markdown("<div style='text-align:center;margin:8px 0;color:#A0A0C0;font-size:0.85rem;'>— OR —</div>", unsafe_allow_html=True)
    if st.sidebar.button("📊 Load Sample Sales Dataset", key="load_sample_btn", use_container_width=True):
        from config import DATA_DIR
        sample_path = DATA_DIR / "sample_sales.csv"
        if sample_path.exists():
            with st.spinner("🔄 Processing sample dataset..."):
                df = pd.read_csv(sample_path)
                st.session_state.uploaded_data = df
                cleaned, log = DataProcessor.clean(df)
                st.session_state.cleaned_data = cleaned
                st.session_state.processing_log = log
                st.session_state.dataset_name = "sample_sales.csv"
                if not any(ds["name"] == "sample_sales.csv" for ds in st.session_state.datasets_history):
                    st.session_state.datasets_history.append({
                        "name": "sample_sales.csv",
                        "rows": len(df),
                        "cols": len(df.columns),
                    })
                add_notification("Sample dataset loaded successfully!", "success")
            st.rerun()
        else:
            st.sidebar.error("Sample dataset file not found.")



# ═══════════════════════════════════════════════════════════════════════
#  LANDING PAGE (no dataset)
# ═══════════════════════════════════════════════════════════════════════
def show_landing():
    """Show the landing page when no dataset is uploaded."""
    st.markdown("""
    <div style="text-align:center; padding:60px 20px;">
        <div class="hero-title">🧠 AI Data Analyst</div>
        <div class="hero-subtitle">
            Upload any CSV or Excel file and let AI transform your data into actionable insights
        </div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    features = [
        ("📊", "Smart Analysis", "Automatic EDA, cleaning, and profiling"),
        ("🤖", "AI Chatbot", "Ask questions in natural language"),
        ("📈", "Visualizations", "10+ interactive chart types"),
        ("🧪", "Machine Learning", "Train models on your data"),
    ]
    for col, (icon, title, desc) in zip([col1, col2, col3, col4], features):
        with col:
            st.markdown(f"""
            <div class="premium-card" style="text-align:center; min-height:180px;">
                <div style="font-size:2.5rem; margin-bottom:8px;">{icon}</div>
                <h4 style="margin:4px 0;">{title}</h4>
                <p style="font-size:0.85rem; color:#A0A0C0;">{desc}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")
    st.info("👈 Upload a dataset from the sidebar to begin your analysis journey!")


# ═══════════════════════════════════════════════════════════════════════
#  DASHBOARD OVERVIEW TAB
# ═══════════════════════════════════════════════════════════════════════
def tab_overview(df, cleaned):
    """Dataset overview with KPI cards and preview."""
    info = get_dataframe_info(df)

    # KPI Cards
    st.markdown(section_header("📊 Dataset Overview"), unsafe_allow_html=True)
    c1, c2, c3, c4, c5 = st.columns(5)
    with c1:
        st.markdown(kpi_card("📋", "Rows", format_number(info["rows"])), unsafe_allow_html=True)
    with c2:
        st.markdown(kpi_card("📊", "Columns", info["columns"], "#00D4AA"), unsafe_allow_html=True)
    with c3:
        st.markdown(kpi_card("❓", "Missing", format_number(info["missing_total"]), "#FFB547"), unsafe_allow_html=True)
    with c4:
        st.markdown(kpi_card("📑", "Duplicates", format_number(info["duplicates"]), "#FF6B6B"), unsafe_allow_html=True)
    with c5:
        st.markdown(kpi_card("💾", "Memory", format_bytes(info["memory"]), "#54A0FF"), unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Data Preview
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown(section_header("🔍 Data Preview"), unsafe_allow_html=True)
        st.dataframe(df.head(15), use_container_width=True, height=400)

    with col2:
        st.markdown(section_header("📋 Column Info"), unsafe_allow_html=True)
        dtype_df = pd.DataFrame({
            "Column": df.columns,
            "Type": df.dtypes.astype(str).values,
            "Non-Null": df.notnull().sum().values,
        })
        st.dataframe(dtype_df, use_container_width=True, height=400)

    # Data Quality Report
    st.markdown(section_header("🏥 Data Quality Report"), unsafe_allow_html=True)
    quality = DataProcessor.quality_report(df)
    st.dataframe(quality, use_container_width=True)

    # Cleaning Log
    if st.session_state.processing_log:
        st.markdown(section_header("🧹 Auto-Cleaning Log"), unsafe_allow_html=True)
        for entry in st.session_state.processing_log:
            st.markdown(f"<div class='notification'>{entry}</div>", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════
#  EDA TAB
# ═══════════════════════════════════════════════════════════════════════
def tab_eda(df, cleaned):
    """Exploratory Data Analysis tab."""
    st.markdown(section_header("📈 Exploratory Data Analysis"), unsafe_allow_html=True)

    # Statistical Summary
    st.markdown("### 📊 Statistical Summary")
    st.dataframe(df.describe(include="all").round(2), use_container_width=True)

    col1, col2 = st.columns(2)

    with col1:
        # Correlation Heatmap
        st.markdown("### 🔗 Correlation Heatmap")
        fig = VizManager.heatmap(cleaned)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        # Missing Values
        st.markdown("### ❓ Missing Values")
        fig = VizManager.missing_values_chart(df)
        if fig:
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.success("✅ No missing values found!")

    # Distribution Analysis
    st.markdown("### 📊 Distribution Analysis")
    fig = VizManager.distribution_grid(cleaned)
    if fig:
        st.plotly_chart(fig, use_container_width=True)

    # Outlier Detection
    st.markdown("### 🔍 Outlier Detection")
    outlier_df = DataProcessor.detect_outliers(cleaned)
    if not outlier_df.empty:
        st.dataframe(outlier_df, use_container_width=True)
        fig = VizManager.outlier_box_plots(cleaned)
        if fig:
            st.plotly_chart(fig, use_container_width=True)

    # AI Insights
    st.markdown("### 🧠 AI-Generated Insights")
    if st.button("🧠 Generate AI Insights", key="btn_insights", use_container_width=True):
        with st.spinner("🤖 AI is analyzing your data..."):
            insights = DataChatbot.generate_insights(cleaned)
            st.session_state.analysis_results["insights"] = insights
    if "insights" in st.session_state.get("analysis_results", {}):
        st.markdown(st.session_state.analysis_results["insights"])


# ═══════════════════════════════════════════════════════════════════════
#  AI CHATBOT TAB
# ═══════════════════════════════════════════════════════════════════════
def tab_chatbot(df, cleaned):
    """AI Chatbot with ChatGPT-style interface."""
    st.markdown(section_header("🤖 AI Data Analyst Chat"), unsafe_allow_html=True)

    # Suggested prompts
    st.markdown("**💡 Suggested Questions:**")
    prompt_cols = st.columns(4)
    selected_prompt = None
    for i, prompt in enumerate(SUGGESTED_PROMPTS[:8]):
        with prompt_cols[i % 4]:
            if st.button(prompt, key=f"prompt_{i}", use_container_width=True):
                selected_prompt = prompt

    st.markdown("---")

    # Chat history display
    for msg in st.session_state.chat_history:
        st.markdown(chat_bubble(msg["role"], msg["content"]), unsafe_allow_html=True)

    # Input
    question = st.chat_input("Ask anything about your dataset...")
    if selected_prompt:
        question = selected_prompt

    if question:
        # Add user message
        st.session_state.chat_history.append({"role": "user", "content": question})
        st.markdown(chat_bubble("user", question), unsafe_allow_html=True)

        # Get AI response
        with st.spinner("🧠 AI is thinking..."):
            answer = DataChatbot.ask(cleaned, question)

        st.session_state.chat_history.append({"role": "ai", "content": answer})
        st.markdown(chat_bubble("ai", answer), unsafe_allow_html=True)
        st.rerun()

    # Chat controls
    if st.session_state.chat_history:
        st.markdown("---")
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("🗑️ Clear Chat", key="clear_chat", use_container_width=True):
                st.session_state.chat_history = []
                st.rerun()
        with col2:
            if st.button("📋 Copy Last Response", key="copy_resp", use_container_width=True):
                if st.session_state.chat_history:
                    last = st.session_state.chat_history[-1]["content"]
                    st.code(last)
        with col3:
            if st.button("📥 Download Chat", key="dl_chat", use_container_width=True):
                chat_text = "\n\n".join(
                    [f"{'You' if m['role']=='user' else 'AI'}: {m['content']}"
                     for m in st.session_state.chat_history]
                )
                st.download_button("💾 Save", chat_text, "chat_history.txt", use_container_width=True)


# ═══════════════════════════════════════════════════════════════════════
#  VISUALIZATION TAB
# ═══════════════════════════════════════════════════════════════════════
def tab_visualization(df, cleaned):
    """Interactive visualization builder."""
    st.markdown(section_header("📈 Visualization Studio"), unsafe_allow_html=True)

    numeric_cols = cleaned.select_dtypes(include=["number"]).columns.tolist()
    all_cols = cleaned.columns.tolist()

    chart_type = st.selectbox("📊 Select Chart Type", [
        "Bar Chart", "Line Chart", "Pie Chart", "Histogram",
        "Scatter Plot", "Box Plot", "Heatmap", "Area Chart",
    ], key="chart_type")

    fig = None

    if chart_type == "Histogram":
        col = st.selectbox("Select Column", numeric_cols, key="hist_col")
        if col:
            fig = VizManager.histogram(cleaned, col)

    elif chart_type == "Box Plot":
        col = st.selectbox("Select Column", numeric_cols, key="box_col")
        if col:
            fig = VizManager.box_plot(cleaned, col)

    elif chart_type == "Heatmap":
        fig = VizManager.heatmap(cleaned)

    elif chart_type in ["Bar Chart", "Line Chart", "Area Chart"]:
        c1, c2 = st.columns(2)
        with c1:
            x = st.selectbox("X-Axis", all_cols, key="xy_x")
        with c2:
            y = st.selectbox("Y-Axis", numeric_cols, key="xy_y")
        if x and y:
            if chart_type == "Bar Chart":
                fig = VizManager.bar_chart(cleaned, x, y)
            elif chart_type == "Line Chart":
                fig = VizManager.line_chart(cleaned, x, y)
            else:
                fig = VizManager.area_chart(cleaned, x, y)

    elif chart_type == "Pie Chart":
        c1, c2 = st.columns(2)
        with c1:
            names = st.selectbox("Labels", all_cols, key="pie_names")
        with c2:
            values = st.selectbox("Values", numeric_cols, key="pie_vals")
        if names and values:
            fig = VizManager.pie_chart(cleaned, names, values)

    elif chart_type == "Scatter Plot":
        c1, c2, c3 = st.columns(3)
        with c1:
            x = st.selectbox("X-Axis", numeric_cols, key="scatter_x")
        with c2:
            y_opts = [c for c in numeric_cols if c != x] if numeric_cols else []
            y = st.selectbox("Y-Axis", y_opts, key="scatter_y")
        with c3:
            cat_cols = cleaned.select_dtypes(include=["object", "category"]).columns.tolist()
            color = st.selectbox("Color (optional)", ["None"] + cat_cols, key="scatter_c")
        if x and y:
            color_val = color if color != "None" else None
            fig = VizManager.scatter_plot(cleaned, x, y, color=color_val)

    if fig:
        st.plotly_chart(fig, use_container_width=True)


# ═══════════════════════════════════════════════════════════════════════
#  MACHINE LEARNING TAB
# ═══════════════════════════════════════════════════════════════════════
def tab_ml(df, cleaned):
    """Machine Learning model training interface."""
    st.markdown(section_header("🧪 Machine Learning Lab"), unsafe_allow_html=True)

    all_cols = cleaned.columns.tolist()
    numeric_cols = cleaned.select_dtypes(include=["number"]).columns.tolist()

    if len(numeric_cols) < 2:
        st.warning("⚠️ Need at least 2 numeric columns for ML.")
        return

    c1, c2 = st.columns(2)
    with c1:
        target = st.selectbox("🎯 Target Variable", all_cols, key="ml_target")
    with c2:
        model_name = st.selectbox("🤖 Model", list(ML_MODELS.keys()), key="ml_model")

    features = st.multiselect(
        "📊 Feature Columns (leave empty for auto-select)",
        [c for c in all_cols if c != target],
        key="ml_features",
    )

    # Model-specific parameters
    kwargs = {}
    if model_name == "K-Means Clustering":
        kwargs["n_clusters"] = st.slider("Number of Clusters", 2, 10, 3, key="ml_k")
    if model_name in ["Decision Tree", "Random Forest"]:
        kwargs["max_depth"] = st.slider("Max Depth", 2, 20, 10, key="ml_depth")
    if model_name == "Random Forest":
        kwargs["n_estimators"] = st.slider("Number of Trees", 10, 200, 100, key="ml_trees")

    test_size = st.slider("Test Size (%)", 10, 40, 20, key="ml_test") / 100

    if st.button("🚀 Train Model", key="btn_train", use_container_width=True):
        with st.spinner("🧪 Training model..."):
            try:
                data = MLEngine.prepare_data(
                    cleaned, target,
                    feature_cols=features if features else None,
                    test_size=test_size,
                )
                results = MLEngine.train_model(ML_MODELS[model_name], data, **kwargs)
                st.session_state.ml_results = results
                st.success("✅ Model trained successfully!")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

    # Display results
    if st.session_state.get("ml_results"):
        results = st.session_state.ml_results
        st.markdown("### 📊 Model Results")

        if results["model_type"] == "clustering":
            c1, c2 = st.columns(2)
            with c1:
                st.markdown(kpi_card("📊", "Silhouette Score",
                                     results["silhouette_score"]), unsafe_allow_html=True)
            with c2:
                st.markdown(kpi_card("📈", "Inertia",
                                     format_number(results["inertia"]), "#00D4AA"), unsafe_allow_html=True)
        else:
            metrics = results["metrics"]
            cols = st.columns(len(metrics))
            icons = ["📊", "🎯", "📈", "📉"]
            colors = ["#6C63FF", "#00D4AA", "#FFB547", "#54A0FF"]
            for i, (key, val) in enumerate(metrics.items()):
                with cols[i]:
                    st.markdown(kpi_card(icons[i % 4], key.upper().replace("_", " "),
                                         val, colors[i % 4]), unsafe_allow_html=True)

        # Feature Importance
        if results.get("feature_importances"):
            st.markdown("### 🎯 Feature Importance")
            fig = VizManager.feature_importance_chart(results["feature_importances"])
            st.plotly_chart(fig, use_container_width=True)

        # Predictions vs Actual
        if results["model_type"] in ["regression", "classification"]:
            st.markdown("### 📈 Predictions vs Actual")
            pred_df = pd.DataFrame({
                "Actual": results["y_test"][:50],
                "Predicted": results["y_pred"][:50],
            })
            st.dataframe(pred_df, use_container_width=True)


# ═══════════════════════════════════════════════════════════════════════
#  REPORTS TAB
# ═══════════════════════════════════════════════════════════════════════
def tab_reports(df, cleaned):
    """Report export interface."""
    st.markdown(section_header("📄 Report Center"), unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="premium-card" style="text-align:center;">
            <div style="font-size:2rem;">📊</div>
            <h4>Excel Report</h4>
            <p style="font-size:0.85rem; color:#A0A0C0;">Multi-sheet Excel with data, summary, and stats</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("📊 Export Excel", key="exp_excel", use_container_width=True):
            with st.spinner("Generating..."):
                path = ReportGenerator.excel_report(cleaned, f"report_{st.session_state.dataset_name}.xlsx")
                buffer = ReportGenerator.get_download_buffer(cleaned, "xlsx")
                st.download_button("💾 Download Excel", buffer,
                                   f"report_{st.session_state.dataset_name}.xlsx",
                                   use_container_width=True)
                st.success(f"✅ Saved to {path}")

    with col2:
        st.markdown("""
        <div class="premium-card" style="text-align:center;">
            <div style="font-size:2rem;">📄</div>
            <h4>PDF Report</h4>
            <p style="font-size:0.85rem; color:#A0A0C0;">Professional report with tables and insights</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("📄 Export PDF", key="exp_pdf", use_container_width=True):
            with st.spinner("Generating..."):
                summary = DataProcessor.summarize(df)
                summary_text = (f"Dataset has {summary['rows']:,} rows and {summary['columns']} columns. "
                                f"Missing values: {summary['missing_values']:,}. "
                                f"Duplicates: {summary['duplicates']:,}.")
                insights = st.session_state.get("analysis_results", {}).get("insights", "")
                path = ReportGenerator.pdf_report(
                    cleaned, f"report_{st.session_state.dataset_name}.pdf",
                    summary_text, insights,
                )
                with open(path, "rb") as f:
                    st.download_button("💾 Download PDF", f.read(),
                                       f"report_{st.session_state.dataset_name}.pdf",
                                       mime="application/pdf", use_container_width=True)
                st.success(f"✅ Saved to {path}")

    with col3:
        st.markdown("""
        <div class="premium-card" style="text-align:center;">
            <div style="font-size:2rem;">🧹</div>
            <h4>Cleaned Dataset</h4>
            <p style="font-size:0.85rem; color:#A0A0C0;">Download the auto-cleaned CSV</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("🧹 Export Cleaned CSV", key="exp_csv", use_container_width=True):
            buffer = ReportGenerator.get_download_buffer(cleaned, "csv")
            st.download_button("💾 Download CSV", buffer,
                               f"cleaned_{st.session_state.dataset_name}.csv",
                               mime="text/csv", use_container_width=True)


# ═══════════════════════════════════════════════════════════════════════
#  MAIN DASHBOARD
# ═══════════════════════════════════════════════════════════════════════
def show_dashboard():
    """Main dashboard with all tabs."""
    handle_file_upload()

    if st.session_state.uploaded_data is None:
        show_landing()
        return

    df = st.session_state.uploaded_data
    cleaned = st.session_state.cleaned_data

    # Dataset info in sidebar
    st.sidebar.markdown("---")
    st.sidebar.markdown(f"### 📊 {st.session_state.dataset_name}")
    st.sidebar.markdown(f"**{len(df):,}** rows × **{len(df.columns)}** columns")
    st.sidebar.markdown(f"Memory: **{format_bytes(df.memory_usage(deep=True).sum())}**")

    # Main tabs
    tabs = st.tabs([
        "📊 Overview",
        "📈 EDA",
        "🤖 AI Chat",
        "📉 Visualize",
        "🧪 ML Lab",
        "📄 Reports",
    ])

    with tabs[0]:
        tab_overview(df, cleaned)
    with tabs[1]:
        tab_eda(df, cleaned)
    with tabs[2]:
        tab_chatbot(df, cleaned)
    with tabs[3]:
        tab_visualization(df, cleaned)
    with tabs[4]:
        tab_ml(df, cleaned)
    with tabs[5]:
        tab_reports(df, cleaned)
