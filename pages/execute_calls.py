import streamlit as st
from calleragent import execute_pending_calls

# Function to execute calls
def page_calls():
    st.title("Execute Calls")
    
    result = execute_pending_calls()