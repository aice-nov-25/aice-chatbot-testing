"""
UI-related functions for the Streamlit chatbot interface.
"""
import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage
from typing import Tuple

from lib.config import AppMode, UIConstants, ModelRegistry


def setup_page():
    """Set up the main page layout and title"""
    st.title(UIConstants.APP_TITLE)
    st.caption(UIConstants.APP_CAPTION)


def initialize_session_state():
    """Initialize Streamlit session state variables"""
    if "messages" not in st.session_state:
        st.session_state.messages = [AIMessage(content="How can I help you?")]
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    if "debug_info" not in st.session_state:
        st.session_state.debug_info = []


def display_chat_history():
    """Display existing chat messages"""
    for message in st.session_state.chat_history:
        if isinstance(message, AIMessage):
            with st.chat_message("assistant"):
                st.write(message.content)
        elif isinstance(message, HumanMessage):
            with st.chat_message("user"):
                st.write(message.content)


def render_sidebar() -> Tuple[str, str]:
    """Render sidebar with mode and model selection
    
    Returns:
        Tuple of (app_mode, selected_model)
    """
    # App mode selection
    st.sidebar.title("Chatbot Mode")
    app_mode = st.sidebar.radio(
        "Select mode:",
        [AppMode.SIMPLE_CHAT.value, AppMode.WEB_BROWSER.value],
        index=0
    )
    
    # Model selection
    st.sidebar.title("AI Model")
    available_models = ModelRegistry.get_available_models()
    
    selected_model = st.sidebar.selectbox(
        "Select AI Model:",
        options=list(available_models.keys()),
        format_func=lambda x: available_models[x],
        index=0
    )
    
    # Store selected model in session state
    st.session_state.selected_model = selected_model
    
    return app_mode, selected_model


def render_debug_info():
    """Render debug information in sidebar"""
    with st.sidebar.expander("Debug Info"):
        for info in st.session_state.debug_info:
            st.code(info)


def render_docker_info():
    """Render Docker help information in sidebar"""
    with st.sidebar.expander("MCP Docker Info"):
        st.markdown("""
        If you encounter issues with the web browser agent:
        1. Make sure Docker is running
        2. Pre-pull the MCP image: `docker pull mcr.microsoft.com/playwright/mcp`
        3. Check Docker permissions
        """)


def show_docker_status(status_message: str):
    """Show Docker connection status in sidebar"""
    if "Connecting" in status_message:
        st.sidebar.info(status_message)
    elif "✅" in status_message:
        st.sidebar.success(status_message)
    elif "❌" in status_message:
        st.sidebar.error(status_message)


def get_user_input() -> str:
    """Get user input from chat interface
    
    Returns:
        User input string, empty if no input
    """
    return st.chat_input("Type your message...")


def display_user_message(user_input: str):
    """Display user message in chat interface"""
    st.session_state.chat_history.append(HumanMessage(content=user_input))
    with st.chat_message("user"):
        st.write(user_input)


def create_response_container():
    """Create a container for streaming AI responses
    
    Returns:
        Streamlit container for displaying responses
    """
    return st.empty()


def update_response_container(container, content: str, is_streaming: bool = False):
    """Update response container with content"""
    if is_streaming:
        container.markdown(content + "▌")
    else:
        container.markdown(content)


def add_ai_response_to_history(content: str):
    """Add AI response to chat history"""
    st.session_state.chat_history.append(AIMessage(content=content))