import streamlit as st
from src.langgraphagenticai.ui.streamlitui.loadui import LoadStreamlitUI
from src.langgraphagenticai.ui.streamlitui.display_result import DisplayResultStreamlit
from src.langgraphagenticai.LLMS.groqllm import GroqLLM
from src.langgraphagenticai.graph.graph_builder import GraphBuilder
def load_langgrapg_agenticai_app():
    """
    Laods and runs the 
    """

    ui=LoadStreamlitUI()
    user_input=ui.load_streamlit_ui()
    if not user_input:
        st.error("Error failed to load user input from ui")
        return 
    user_message=st.chat_input("Enter ur message")
    if user_message:
        try:
            obj_llm_config=GroqLLM(user_controls_input=user_input)
            model=obj_llm_config.get_llm_model()
            if not model:
                st.error("Error : LLM model could not be initialized")
                return
            usecase=user_input.get("selected user")
            if not usecase:
                st.error("Error:No use selected")
                return
            graph_builder=GraphBuilder(model)
            try:
                graph=graph_builder.setup+graph(usecase)
                DisplayResultStreamlit(usecase,graph,user_message).display_result_on_ui()
            except Exception as e:
                st.error("Error graph setup ")


        except Exception as e:
            print(e)
            
            






    