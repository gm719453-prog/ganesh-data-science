"""
AI Chatbot module for AI Data Analyst.
Uses Google Gemini via LangChain for natural language data analysis.
Falls back to a local rule-based engine if no API key is set.
"""
import os
import re
import pandas as pd
import streamlit as st
from config import GEMINI_API_KEY
from utils import logger


class DataChatbot:
    """AI-powered chatbot for dataset Q&A."""

    @staticmethod
    def _get_dataset_context(df: pd.DataFrame) -> str:
        """Build a rich context string from the dataframe."""
        info_parts = []
        info_parts.append(f"Shape: {df.shape[0]} rows × {df.shape[1]} columns")
        info_parts.append(f"Columns: {', '.join(df.columns.tolist())}")

        # Data types
        dtypes = df.dtypes.astype(str).to_dict()
        info_parts.append(f"Data types: {dtypes}")

        # Numeric summary
        numeric = df.select_dtypes(include=["number"])
        if not numeric.empty:
            info_parts.append(f"Numeric summary:\n{numeric.describe().to_string()}")

        # Categorical summary
        cat = df.select_dtypes(include=["object", "category"])
        if not cat.empty:
            for col in cat.columns[:5]:
                top5 = df[col].value_counts().head(5)
                info_parts.append(f"Top values in '{col}': {top5.to_dict()}")

        # Sample rows
        info_parts.append(f"Sample data (first 3 rows):\n{df.head(3).to_string()}")

        # Missing values
        missing = df.isnull().sum()
        if missing.sum() > 0:
            info_parts.append(f"Missing values: {missing[missing > 0].to_dict()}")

        return "\n".join(info_parts)

    @classmethod
    def ask(cls, df: pd.DataFrame, question: str) -> str:
        """Answer a question about the dataset using OpenAI, Gemini, or fallback."""
        from config import OPENAI_API_KEY, GEMINI_API_KEY
        if OPENAI_API_KEY:
            return cls._ask_openai(df, question)
        elif GEMINI_API_KEY:
            return cls._ask_gemini(df, question)
        return cls._ask_local(df, question)

    @classmethod
    def _ask_openai(cls, df: pd.DataFrame, question: str) -> str:
        """Use OpenAI ChatOpenAI via LangChain to answer."""
        try:
            from langchain_openai import ChatOpenAI
            from langchain_core.prompts import ChatPromptTemplate
            from langchain_core.output_parsers import StrOutputParser
            from config import OPENAI_API_KEY

            context = cls._get_dataset_context(df)

            prompt = ChatPromptTemplate.from_messages([
                ("system", """You are an expert data analyst AI assistant. You analyze datasets and provide
accurate, insightful answers. Use ONLY the provided dataset information to answer.
Format your responses with markdown. Include relevant numbers and statistics.
If asked for a visualization, describe what chart would be best and what it would show.
If you cannot answer from the data, say so clearly."""),
                ("human", """Dataset Information:
{context}

User Question: {question}

Provide a detailed, professional answer:"""),
            ])

            llm = ChatOpenAI(
                model="gpt-4o-mini",
                api_key=OPENAI_API_KEY,
                temperature=0.3,
            )

            chain = prompt | llm | StrOutputParser()
            response = chain.invoke({"context": context, "question": question})
            return response

        except Exception as e:
            logger.error(f"OpenAI API error: {e}")
            return f"⚠️ OpenAI Error: {str(e)}\n\nFalling back to local analysis...\n\n{cls._ask_local(df, question)}"

    @classmethod
    def _ask_gemini(cls, df: pd.DataFrame, question: str) -> str:
        """Use Google Gemini via LangChain to answer."""
        try:
            from langchain_google_genai import ChatGoogleGenerativeAI
            from langchain_core.prompts import ChatPromptTemplate
            from langchain_core.output_parsers import StrOutputParser

            context = cls._get_dataset_context(df)

            prompt = ChatPromptTemplate.from_messages([
                ("system", """You are an expert data analyst AI assistant. You analyze datasets and provide
accurate, insightful answers. Use ONLY the provided dataset information to answer.
Format your responses with markdown. Include relevant numbers and statistics.
If asked for a visualization, describe what chart would be best and what it would show.
If you cannot answer from the data, say so clearly."""),
                ("human", """Dataset Information:
{context}

User Question: {question}

Provide a detailed, professional answer:"""),
            ])

            llm = ChatGoogleGenerativeAI(
                model="gemini-2.0-flash",
                google_api_key=GEMINI_API_KEY,
                temperature=0.3,
            )

            chain = prompt | llm | StrOutputParser()
            response = chain.invoke({"context": context, "question": question})
            return response

        except Exception as e:
            logger.error(f"Gemini API error: {e}")
            return f"⚠️ AI Error: {str(e)}\n\nFalling back to local analysis...\n\n{cls._ask_local(df, question)}"

    @classmethod
    def _ask_local(cls, df: pd.DataFrame, question: str) -> str:
        """Rule-based fallback when no API key is available."""
        q = question.lower().strip()
        numeric = df.select_dtypes(include=["number"])

        # Summary / describe
        if any(w in q for w in ["summary", "summarize", "describe", "overview", "explain"]):
            desc = df.describe(include="all").round(2)
            return f"### 📊 Dataset Summary\n\n" \
                   f"- **Rows:** {len(df):,}\n" \
                   f"- **Columns:** {len(df.columns)}\n" \
                   f"- **Numeric columns:** {len(numeric.columns)}\n" \
                   f"- **Missing values:** {int(df.isnull().sum().sum()):,}\n\n" \
                   f"```\n{desc.to_string()}\n```"

        # Total / sum
        if any(w in q for w in ["total", "sum"]):
            if not numeric.empty:
                totals = numeric.sum().round(2)
                result = "\n".join([f"- **{col}:** {val:,.2f}" for col, val in totals.items()])
                return f"### 📈 Column Totals\n\n{result}"

        # Average / mean
        if any(w in q for w in ["average", "mean", "avg"]):
            if not numeric.empty:
                means = numeric.mean().round(2)
                result = "\n".join([f"- **{col}:** {val:,.2f}" for col, val in means.items()])
                return f"### 📊 Column Averages\n\n{result}"

        # Maximum / highest / best / most
        if any(w in q for w in ["maximum", "max", "highest", "best", "most", "top", "largest"]):
            results = []
            for col in numeric.columns:
                idx = df[col].idxmax()
                results.append(f"- **{col}:** {df[col].max():,.2f} (row {idx})")
            if results:
                return f"### 🏆 Maximum Values\n\n" + "\n".join(results)

        # Minimum / lowest / worst / least
        if any(w in q for w in ["minimum", "min", "lowest", "worst", "least"]):
            results = []
            for col in numeric.columns:
                idx = df[col].idxmin()
                results.append(f"- **{col}:** {df[col].min():,.2f} (row {idx})")
            if results:
                return f"### 📉 Minimum Values\n\n" + "\n".join(results)

        # Correlation
        if any(w in q for w in ["correlation", "correlated", "relationship"]):
            if len(numeric.columns) >= 2:
                corr = numeric.corr().round(3)
                return f"### 🔗 Correlation Matrix\n\n```\n{corr.to_string()}\n```"

        # Missing values
        if any(w in q for w in ["missing", "null", "empty", "nan"]):
            missing = df.isnull().sum()
            missing = missing[missing > 0]
            if missing.empty:
                return "✅ No missing values found in the dataset!"
            result = "\n".join([f"- **{col}:** {val} ({val/len(df)*100:.1f}%)" for col, val in missing.items()])
            return f"### ❓ Missing Values\n\n{result}"

        # Unique values
        if any(w in q for w in ["unique", "distinct", "categories"]):
            unique = df.nunique()
            result = "\n".join([f"- **{col}:** {val}" for col, val in unique.items()])
            return f"### 🔢 Unique Values per Column\n\n{result}"

        # Column names
        if any(w in q for w in ["columns", "fields", "features", "variables"]):
            cols = "\n".join([f"- **{col}** ({df[col].dtype})" for col in df.columns])
            return f"### 📋 Dataset Columns\n\n{cols}"

        # Default
        return f"### 📊 Quick Dataset Info\n\n" \
               f"- **Rows:** {len(df):,}\n" \
               f"- **Columns:** {len(df.columns)}\n" \
               f"- **Numeric columns:** {', '.join(numeric.columns[:5])}\n\n" \
               f"💡 *Try asking about totals, averages, maximums, correlations, or missing values.*\n\n" \
               f"🔑 *For AI-powered answers, add your Gemini API key to the `.env` file.*"

    @classmethod
    def generate_insights(cls, df: pd.DataFrame) -> str:
        """Generate AI-powered insights about the dataset."""
        question = (
            "Analyze this dataset comprehensively. Provide: "
            "1) Key business insights, "
            "2) Notable trends or patterns, "
            "3) Potential outliers or anomalies, "
            "4) Risk areas, "
            "5) Growth opportunities, "
            "6) Actionable recommendations. "
            "Format with clear headers and bullet points."
        )
        return cls.ask(df, question)
