import os
import pandas as pd
import streamlit as st
from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

class DataChatbot:
    @staticmethod
    def _build_prompt(summary: str, question: str):
        template = (
            "You are a data analyst assistant. Use only the following dataset summary to answer the question.\n"
            "Dataset Summary:\n{summary}\n"
            "Question: {question}\n"
            "Answer in a professional, concise manner."
        )
        return PromptTemplate(input_variables=["summary", "question"], template=template)

    @classmethod
    def ask(cls, df: pd.DataFrame, question: str):
        numeric_summary = df.describe(include="all").to_string()
        prompt = cls._build_prompt(numeric_summary, question)
        llm = OpenAI(temperature=0.2)
        chain = LLMChain(llm=llm, prompt=prompt)
        return chain.run(summary=numeric_summary, question=question)
