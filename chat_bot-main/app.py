import streamlit as st
from utils.chat_history_manager import load_chat_history, save_chat_history
from dotenv import load_dotenv
import requests
import os

load_dotenv()

# Get Flask backend URL and port from environment variables, with default values as fallback
FLASK_PORT = int(os.getenv("FLASK_PORT", 5000))
FLASK_BACKEND_URL = f"http://localhost:{FLASK_PORT}/chat"

def run_UI(api_key):
    st.title("RAG BOT")
    st.markdown(
        """
        <style>
        .user-msg {
            background-color: gray;
            padding: 10px;
            border-radius: 10px;
            text-align: right;
            width: fit-content;
            float: right;
            clear: both;
            margin: 5px 0;
        }
        .bot-msg {
            padding: 10px;
            border-radius: 10px;
            text-align: left;
            width: fit-content;
            float: left;
            clear: both;
            margin: 5px 0;
        }
        .thinking-indicator {
            display: inline-flex;
            align-items: center;
            padding: 8px 12px;
            border-radius: 10px;
            background-color: #2d3748;
            border: 1px solid #4a5568;
            margin: 5px 0;
            float: left;
            clear: both;
        }
        .thinking-dots {
            display: inline-flex;
            gap: 4px;
        }
        .thinking-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background-color: #a0aec0;
            animation: thinking-bounce 1.4s ease-in-out infinite both;
        }
        .thinking-dot:nth-child(1) { animation-delay: -0.32s; }
        .thinking-dot:nth-child(2) { animation-delay: -0.16s; }
        .thinking-dot:nth-child(3) { animation-delay: 0s; }
        @keyframes thinking-bounce {
            0%, 80%, 100% {
                transform: scale(0);
            }
            40% {
                transform: scale(1);
            }
        }
        .thinking-text {
            margin-left: 8px;
            color: #a0aec0;
            font-style: italic;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    
    # Load existing chat history if not already in session state
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = load_chat_history(api_key)

    # Display existing chat history
    for message in st.session_state.chat_history:
        st.markdown(
            f"<div class='user-msg'>{message['user']}</div>",
            unsafe_allow_html=True,
        )
        st.write("")

        st.markdown(
            f"<div class='bot-msg'>{message['bot']}</div>",
            unsafe_allow_html=True,
        )
        st.write("")

    query = st.chat_input("Enter your message here:")

    if query and api_key:
        # Display the user's message immediately
        st.markdown(
            f"<div class='user-msg'>{query}</div>",
            unsafe_allow_html=True,
        )
        st.write("")
        
        # Create an empty container for the thinking indicator
        thinking_placeholder = st.empty()
        
        # Show thinking animation
        thinking_placeholder.markdown(
            """
            <div class='thinking-indicator'>
                <div class='thinking-dots'>
                    <div class='thinking-dot'></div>
                    <div class='thinking-dot'></div>
                    <div class='thinking-dot'></div>
                </div>
                <span class='thinking-text'>Bot is thinking...</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        
        # Send request to Flask backend with API key
        response = requests.post(
            FLASK_BACKEND_URL,
            json={"query": query, "api_key": api_key}
        )

        # Clear the thinking indicator immediately
        thinking_placeholder.empty()

        if response.status_code == 200:
            # Get the bot's response from the JSON
            bot_response = response.json().get("response")
            st.session_state.chat_history.append({"user": query, "bot": bot_response})
            
            # Save updated chat history
            save_chat_history(api_key, st.session_state.chat_history)
            
            # Display the bot's response
            st.markdown(
                f"<div class='bot-msg'>{bot_response}</div>",
                unsafe_allow_html=True,
            )
            st.write("")
             
        else:
            st.error("Failed to send message.")

def main():
    # Check if the API key is already stored in session state
    if 'api_key' not in st.session_state:
        api_key = st.text_input("Enter your OpenAI API key:", type="password")
        if api_key:
            st.session_state['api_key'] = api_key
            st.success("API Key stored in session!")
            st.session_state.chat_history = load_chat_history(api_key)
    
    # Run the chatbot if the API key is available
    if 'api_key' in st.session_state and st.session_state['api_key']:
        run_UI(st.session_state['api_key'])
    else:
        st.info("Please enter your OpenAI API key to start the chatbot.")

if __name__ == "__main__":
    print("Chatbot is ready to go...")
    main()
