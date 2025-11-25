"""
Utility functions for the chatbot application.
"""
import os
import sys
import logging
import time
import asyncio
import datetime
import streamlit as st
import traceback

# Configure logging
def setup_logging():
    """Set up logging configuration for the application"""
    log_dir = 'logs'
    os.makedirs(log_dir, exist_ok=True)  # Create logs directory if it doesn't exist
    log_file = os.path.join(log_dir, 'chatbot.log')
    log_level = logging.INFO  # Set to INFO to reduce noise

    # Configure root logger with reduced console output
    logging.basicConfig(
        level=log_level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file, mode='a', encoding='utf-8')
        ]
    )

    # Get a logger for this module
    logger = logging.getLogger('chatbot')
    logger.info(f"Starting new session, logs saved to {log_file}")
        
    return logger, log_file

def add_debug_info(info, logger):
    """Add information to the debug panel (simplified)"""
    # Add to streamlit debug panel if initialized
    if "debug_info" in st.session_state:
        st.session_state.debug_info.append(info)
        # Limit the number of debug entries to avoid consuming too much memory
        if len(st.session_state.debug_info) > 50:
            st.session_state.debug_info = st.session_state.debug_info[-50:]

# Log viewer function removed

def generate_session_id():
    """Generate a unique session ID for tracking interactions"""
    return f"session_{int(time.time())}"

def extract_result(response):
    """Extract content between <r> tags, or return the original if no tags found"""
    import re
    result_pattern = re.compile(r'<r>(.*?)</r>', re.DOTALL)
    match = result_pattern.search(response)
    if match:
        return match.group(1).strip()
    return response