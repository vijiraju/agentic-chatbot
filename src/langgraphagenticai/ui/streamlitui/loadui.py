import streamlit as st
import os
from src.langgraphagenticai.ui.streamlitui.uiconfigfile import Config

class LoadStreamlitUI:
    def __init__(self):
        self.config=Config()
        self.user_controls={
            "selected_llm":"Groq"
        }
    def load_streamlit_ui(self):
        st.set_page_config(page_title="langchain prj"+self.config.get_page_title(),layout="wide")
        st.header(self.config.get_page_title())
        with st.sidebar:
            llm_options=self.config.get_llm_options()
            usecase_options=self.config.get_usecase_options()

            if self.user_controls["selected_llm"]=='Groq':
                
                model_options=self.config.get_groq_model_options()
                model_options1=self.config.get_llm_options()
                self.user_controls["selected_llm_model"]=st.selectbox("Selected LLM",model_options1)
                self.user_controls["selected_groq_model"]=st.selectbox("select model",model_options)
                self.user_controls["GROQ_API_KEY"]=st.session_state["GROQ_API_KEY"]=st.text_input("API key",type="password")
    
            self.user_controls["selected_usecase"]=st.selectbox("Select Usecase",usecase_options)

        return self.user_controls
