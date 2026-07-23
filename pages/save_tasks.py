import streamlit as st
import time
from aiagent import agentic_save
# Creating function so that when we need this function, only then it runs by calling
# Function to create SAVE TASKS UI
def page_tasks():
    st.set_page_config(page_title="Agentic Chat UI - Save Tasks")
    st.subheader("Write a task to delegate and save")
    
    # create a messages list
    if 'messages' not in st.session_state:
        st.session_state.messages = []
        
    # list all previous messages
    for message in st.session_state.messages:
        with st.chat_message(message['role']):
            st.markdown(message['content'])
            
    user_input = st.chat_input("Type your task here")

    if user_input:
        
        message = {
            'role' : 'user',
            'content' : user_input
        }
        
        st.session_state.messages.append(message)
        
        with st.chat_message(message['role']):
            st.markdown(message['content'])
        
        # creating a running input list we will add to over time 
        input_list = {
            'role' : 'user',
            'content'  : user_input
        }
        
        result = agentic_save(input_list=input_list)
        
        message = {
            'role': 'assistant',
            'content': result
        }

        st.session_state.messages.append(message)

        with st.chat_message(message['role']):
            typing_placeholder = st.empty()
            typing_text = ''
            for character in message['content']:
                typing_text += character
                typing_placeholder.markdown(typing_text)
                time.sleep(0.01)
