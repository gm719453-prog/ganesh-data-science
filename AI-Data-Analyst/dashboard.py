import streamlit as st
import pandas as pd
from preprocessing import DataProcessor
from visualization import VizManager
from reports import ReportGenerator
from chatbot import DataChatbot


def show_dashboard():
    st.sidebar.markdown("### Dataset Tools")
    uploaded_file = st.sidebar.file_uploader("Upload CSV or Excel", type=["csv", "xlsx"])
    if uploaded_file is not None:
        df = DataProcessor.load_file(uploaded_file)
        st.session_state.uploaded_data = df
        st.session_state.cleaned_data = DataProcessor.clean(df)
        st.session_state.dataset_name = uploaded_file.name

    if st.session_state.uploaded_data is None:
        st.info("Upload a dataset to begin analysis.")
        return

    df = st.session_state.uploaded_data
    cleaned = st.session_state.cleaned_data

    st.header(f"Dashboard — {st.session_state.dataset_name}")
    st.markdown("### Dataset Overview")
    summary = DataProcessor.summarize(df)
    st.write(summary)
    st.dataframe(VizManager.preview(df))

    st.markdown("### Data Quality Report")
    st.dataframe(DataProcessor.quality_report(df))

    with st.expander("Exploratory Data Analysis"):
        st.markdown("#### Statistical Summary")
        st.dataframe(df.describe(include="all"))
        st.markdown("#### Correlation Heatmap")
        st.plotly_chart(VizManager.heatmap(df), use_container_width=True)

    with st.expander("AI Chatbot"):
        question = st.text_input("Ask a question about your dataset")
        if st.button("Ask AI") and question:
            answer = DataChatbot.ask(cleaned, question)
            st.markdown(answer)
            st.session_state.chat_history.append((question, answer))

    with st.expander("Reports"):
        if st.button("Export Excel Report"):
            path = ReportGenerator.excel_report(cleaned, f"cleaned_{st.session_state.dataset_name}.xlsx")
            st.success(f"Excel report saved to {path}")
        if st.button("Export PDF Summary"):
            summary_text = f"Dataset {st.session_state.dataset_name} has {summary['rows']} rows and {summary['columns']} columns."
            path = ReportGenerator.pdf_report(cleaned, f"report_{st.session_state.dataset_name}.pdf", summary_text)
            st.success(f"PDF report saved to {path}")

    with st.expander("Chat History"):
        for question, answer in st.session_state.chat_history:
            st.markdown(f"**Q:** {question}")
            st.markdown(f"**A:** {answer}")
