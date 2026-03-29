import streamlit as st
from langgraph_backend import chatbot
from langchain_core.messages import HumanMessage

config = {"configurable": {"thread_id": "thread_id"}}

if "chat_message" not in st.session_state:  
    st.session_state.chat_message = []

# ✅ Show previous messages
for msg in st.session_state.chat_message:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Input
user_input = st.chat_input("Ask any question")

if user_input:
    # User message
    with st.chat_message("user"):
        st.write(user_input)

    st.session_state.chat_message.append({
        "role": "user",
        "content": user_input
    })

    # ✅ Send to LangGraph WITH config (memory)
    result = chatbot.invoke(
        {"messages": [HumanMessage(content=user_input)]},
        config=config
    )

    response = result["messages"][-1].content

    # Assistant message
    with st.chat_message("assistant"):
        st.write(response)

    st.session_state.chat_message.append({
        "role": "assistant",
        "content": response
    })