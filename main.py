"""
Refactored AICE Chatbot - Main application entry point
"""
import asyncio
import streamlit as st
from dotenv import load_dotenv
from mcp_use import set_debug

from lib.utils import setup_logging
from lib.config import AppMode
from lib.ui import (
    setup_page, 
    initialize_session_state, 
    display_chat_history,
    render_sidebar, 
    render_debug_info, 
    render_docker_info,
    get_user_input,
    display_user_message,
    create_response_container,
    update_response_container,
    add_ai_response_to_history,
    show_docker_status
)
from lib.ai import create_llm, create_chain, create_mcp_agent, process_mcp_response


class ChatbotApp:
    """Main chatbot application class"""
    
    def __init__(self):
        self.logger = None
        self.log_file = None
        
    def initialize_app(self):
        """Initialize application components"""
        # Set up logging
        self.logger, self.log_file = setup_logging()
        
        # Load environment variables
        load_dotenv()
        set_debug(0)  # Minimal MCP logging
        
        # Log application start
        self.logger.info(f"Application started with log file: {self.log_file}")
    
    def setup_ui(self):
        """Set up the user interface"""
        setup_page()
        initialize_session_state()
        display_chat_history()
        
    def handle_simple_chat(self, llm, user_input: str):
        """Handle simple chatbot interaction"""
        chain = create_chain(llm)
        
        with st.chat_message("assistant"):
            response_container = create_response_container()
            full_response = ""
            
            # Stream the response chunks
            for chunk in chain.stream({
                "chat_history": st.session_state.chat_history,
                "input": user_input
            }):
                full_response += chunk.content
                update_response_container(response_container, full_response, is_streaming=True)
            
            update_response_container(response_container, full_response, is_streaming=False)
            
            # Add AI response to history
            add_ai_response_to_history(full_response)
    
    def handle_mcp_chat(self, llm, user_input: str):
        """Handle MCP agent interaction"""
        try:
            # Docker check notice
            show_docker_status("⏳ Connecting to Docker for MCP service...")
            
            # Create the agent and client
            agent, client = create_mcp_agent(llm)
            
            # Display debug information
            render_debug_info()
            render_docker_info()
            
            # Use the MCP agent
            asyncio.run(process_mcp_response(agent, client, user_input, self.logger))
            
        except Exception as e:
            self.logger.error(f"Failed to initialize MCP agent: {str(e)}")
            error_msg = f"❌ Failed to initialize MCP agent. Make sure Docker is running. Error: {str(e)}"
            st.sidebar.error(error_msg)
            st.error("Web Browser Agent mode requires Docker to be running. Please switch to Simple Chatbot mode or start Docker.")
            return False
        
        return True
    
    def handle_chat_interaction(self, app_mode: str, llm, user_input: str):
        """Handle chat interaction based on app mode"""
        display_user_message(user_input)
        
        if app_mode == AppMode.SIMPLE_CHAT.value:
            self.handle_simple_chat(llm, user_input)
        else:  # Web Browser Agent mode
            self.handle_mcp_chat(llm, user_input)
    
    def run(self):
        """Main application loop"""
        # Initialize application
        self.initialize_app()
        
        # Set up UI
        self.setup_ui()
        
        # Render sidebar and get user selections
        app_mode, selected_model = render_sidebar()
        
        # Create language model with selected model
        llm = create_llm(model_name=selected_model)
        if llm is None:
            return  # Exit if model creation failed
        
        # Handle chat input
        user_input = get_user_input()
        if user_input:
            self.handle_chat_interaction(app_mode, llm, user_input)


def main():
    """Application entry point"""
    app = ChatbotApp()
    app.run()


if __name__ == "__main__":
    main()