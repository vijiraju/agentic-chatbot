from langgraph.graph import StateGraph

from src.langgraphagenticai.state.state import State

from langgraph.graph import START,END

from src.langgraphagenticai.nodes.basic_chatbot_node import BasicChatbotNode

class GraphBuilder:
    def __init__(self,model):
        self.llm=model
        self.graph_builder=StateGraph(State)
    def basic_chatbot_build_graph(self):
        """
        Build a basic chatbot using langgraph. This method initializes a chatbot node using BasicchatbotNode class
        """
        self.basic_chatbot_node=BasicChatbotNode(self.llm)
        self.graph_builder.add_node("chatbot","")
        self.graph_builder.add_edge(START,"chatbot")
        self.graph_builder.add_edge("chtbot",END)
    def setup_graph(self,usecase:str):
        """
        Sets up the graph for selected use case
        """
        if usecase=="Basic Chatbot":
            self.basic_chatbot_build_graph()



