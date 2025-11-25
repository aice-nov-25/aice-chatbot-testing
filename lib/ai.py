"""
Refactored AI-related functions using the new architecture.
"""
import time
import asyncio
import logging
import streamlit as st
import traceback
from langchain_core.messages import AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from mcp_use import MCPAgent, MCPClient

from lib.config import ModelRegistry, MCPConfig, UIConstants
from lib.model_providers import ModelFactory
from lib.utils import extract_result, add_debug_info, generate_session_id
from lib.ui import show_docker_status


def create_llm(model_name=None):
    """Create a language model instance with configurable model
    
    Args:
        model_name (str, optional): Model name. Defaults to default model.
        
    Returns:
        Language model instance, or None if configuration fails
    """
    # Use default model if none specified
    if model_name is None:
        model_name = ModelRegistry.DEFAULT_MODEL
    
    # Validate model selection
    if not ModelRegistry.is_valid_model(model_name):
        available_models = list(ModelRegistry.get_available_models().keys())
        st.error(f"Invalid model: {model_name}. Available models: {available_models}")
        return None
    
    # Get model configuration and create LLM
    config = ModelRegistry.get_model_config(model_name)
    factory = ModelFactory()
    return factory.create_llm(config)


def create_chain(llm):
    """Create a language chain with conversation memory"""
    prompt = ChatPromptTemplate.from_messages([
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{input}")
    ])
    
    chain = prompt | llm
    return chain


def create_mcp_agent(llm):
    """Create an MCP agent with browser capabilities"""
    logger = logging.getLogger('chatbot')
    logger.info("Initializing MCP agent with Docker")
    
    try:
        logger.info(f"MCP config: {MCPConfig.DOCKER_CONFIG}")
        
        # Create the client
        client = MCPClient.from_dict(MCPConfig.DOCKER_CONFIG)
        
        # Show success status
        show_docker_status(UIConstants.MCP_CONFIGURED)
        
    except Exception as e:
        logger.error(f"Failed to create MCP client: {str(e)}")
        error_msg = f"❌ Failed to configure MCP: {str(e)}"
        show_docker_status(error_msg)
        # Create a fallback client
        client = MCPClient.from_dict(MCPConfig.DOCKER_CONFIG)
    
    logger.info("Creating MCP agent")
    
    # Create the agent without system message
    # NOTE: Do not use system_message parameter with Gemini models
    # as this causes compatibility errors with the MCP protocol
    agent = MCPAgent(
        llm=llm, 
        client=client, 
        max_steps=UIConstants.MCP_MAX_STEPS, 
        verbose=True
    )
    
    # Log successful agent creation
    logger.info("MCP agent successfully created")
    show_docker_status(UIConstants.MCP_READY)
    
    return agent, client


async def process_mcp_response(agent, client, user_input, logger):
    """Process user input with the MCP agent and return the response"""
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        status_placeholder = st.empty()
        
        # Generate a unique session ID for tracking this interaction
        session_id = generate_session_id()
        logger.info(f"[{session_id}] Starting new agent interaction")
        
        try:
            # Show thinking status
            message_placeholder.markdown("Thinking...")
            
            # Log the user input
            logger.info(f"[{session_id}] User input: {user_input}")
            
            # Start timing
            start_time = time.time()
            
            # Process the user's request
            status_placeholder.markdown("🔄 Running agent and connecting to Docker...")
            logger.info(f"[{session_id}] Agent execution started with Docker")
            
            # Show UI notification
            show_docker_status(UIConstants.AGENT_BROWSING)
            
            # Execute the agent
            logger.info(f"[{session_id}] Calling agent.run() with input: {user_input[:100]}...")
            full_response = await agent.run(user_input)
            show_docker_status(UIConstants.AGENT_COMPLETED)
            execution_time = time.time() - start_time
            
            # Extract result from full response
            final_response = extract_result(full_response)
            
            # Log completion
            logger.info(f"[{session_id}] Agent execution completed in {execution_time:.2f} seconds")
            
            # Update the UI with the extracted response
            message_placeholder.markdown(final_response)
            status_placeholder.empty()
            st.session_state.chat_history.append(AIMessage(content=final_response))
            logger.info(f"[{session_id}] Response displayed to user")
            
            return final_response
                
        except Exception as e:
            # Get the full exception traceback
            error_traceback = traceback.format_exc()
            error_message = f"An error occurred: {str(e)}"
            
            # Log the error
            logger.error(f"[{session_id}] {error_message}")
            logger.error(f"[{session_id}] Traceback: {error_traceback}")
            
            # Update UI
            message_placeholder.markdown(f"⚠️ {error_message}")
            status_placeholder.empty()
            st.session_state.chat_history.append(AIMessage(content=error_message))
            logger.info(f"[{session_id}] Error displayed to user")
            
            return error_message