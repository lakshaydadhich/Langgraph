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


    with st.chat_message("assistant"):
        ai_message=st.write_stream(message_chunk.content for message_chunk,metadata in chatbot.stream(
            {'messages':[HumanMessage(content=user_input)]},
            config={'configurable':{'thread_id':'thread-1'}},
            stream_mode='messages'
        ))

    st.session_state.chat_message.append({
        "role": "assistant",
        "content": ai_message
    })