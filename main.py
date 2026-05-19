from typing import Annotated
from langgraph.graph import START, END, StateGraph
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import InMemorySaver
from langchain_ollama import ChatOllama
from colorama import Fore

from langgraph.prebuilt import ToolNode

from tool import simple_screener
#creat LLM
llm=ChatOllama(model='qwen2.5:14b')
#CREAT TOOLS
tools=[simple_screener]
tool_node=ToolNode(tools)
#bind LLM with tools
llm_with_tools=llm.bind_tools(tools)


#CREAT STATE
class State(dict):
    messages:Annotated[list,add_messages]
#LLM NODE
def chatbot(state:State):
    # print(state['messages'])
    return {"messages":[llm_with_tools.invoke(state["messages"])]}
#create Router Node
def router(state:State):
    last_massage=state['messages'][-1]
    if hasattr(last_massage,"tool_calls")and last_massage.tool_calls:
        return "tools"
    else:
        return END
#ASSEMBLE GRAPH
graph_Builder=StateGraph(State)
graph_Builder.add_node("Chat_bot",chatbot)
graph_Builder.add_node("tools",chatbot)
graph_Builder.add_edge(START,"Chat_bot")
graph_Builder.add_edge("tools","Chat_bot")
graph_Builder.add_conditional_edges("Chat_bot",router)
#ADD MEMORY
memory = InMemorySaver()
graph=graph_Builder.compile(checkpointer=memory)
#Build Call loop and run
if __name__=="__main__":
    while True:
        prompt=input("pass your prompt:")
        res=graph.invoke({"messages":[{"role":"user","content":prompt}]},config={"configurable":{"thread_id":1234}})
        print(Fore.LIGHTYELLOW_EX+res["messages"][-1].content+Fore.RESET)



