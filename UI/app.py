import streamlit as st
import ollama

# Page configuration
st.set_page_config(page_title="MCP Chatbot", layout="wide")

# Custom CSS for styling
st.markdown("""
<style>
    /* Main app background */
    [data-testid="stAppViewContainer"] {
        background-color: #f5f5f5;
    }

    /* Header/Navbar background */
    [data-testid="stHeader"] {
        background-color: #001029;
    }

    /* Title color */
    [data-testid="stAppViewContainer"] h1 {
        font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
        color: #001029;
    }

    /* Chat input container */
    .st-emotion-cache-1c7y2kd{
        border-color: #FF5000;
    }
    .st-emotion-cache-4oy321{
        border-color: #FF5000;
    }
    .st-emotion-cache-1c7y2kd:focus{
        border-color: #FF5000;
    }
    .st-emotion-cache-4oy321:focus{
        border-color: #FF5000;
    }

    /* General chat message styling */
    [data-testid="stChatMessage"] {
        border-radius: 10px;
        padding: 15px;
        margin: 10px 0;
        font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
        width: fit-content;
        max-width: 70%;
    }

    /* Assistant/Bot messages bubble. */
    div[data-testid="stChatMessage"]:has(div[data-testid="stChatMessageAvatarAssistant"]) {
        background-color: #FFFFFF;
    }

    /* Text inside Assistant/Bot messages. Targets paragraphs. */
    div[data-testid="stChatMessage"]:has(div[data-testid="stChatMessageAvatarAssistant"]) p {
        color: #333333;
    }
    
    /* Text inside Assistant/Bot messages. Targets list items. */
    div[data-testid="stChatMessage"]:has(div[data-testid="stChatMessageAvatarAssistant"]) li {
        color: #333333;
    }

    /* Blockquote styling for Assistant/Bot messages */
    div[data-testid="stChatMessage"]:has(div[data-testid="stChatMessageAvatarAssistant"]) blockquote {
        background-color: #f0f2f6;
        border-left: 5px solid #FF5000;
        padding: 10px;
        margin: 10px 0;
        border-radius: 5px;
        color: #333333; /* Ensure text inside blockquote is also visible */
    }

    /* User messages bubble. */
    div[data-testid="stChatMessage"]:has(div[data-testid="stChatMessageAvatarUser"]) {
        background-color: #FF5000;
    }

    /* Text inside User messages. Targets all text elements. */
    div[data-testid="stChatMessage"]:has(div[data-testid="stChatMessageAvatarUser"]) * {
        color: #FFFFFF !important;
    }

    /* Blinking cursor animation */
    @keyframes blink {
      50% { { opacity: 0; } }
    }
    .blinking-cursor {
      animation: blink 1s step-end infinite;
    }

</style>
""", unsafe_allow_html=True)

# Function to generate Ollama response
def generate_ollama_response(messages):
    try:
        # Stream the response from Ollama, sending the entire chat history
        stream = ollama.chat(
            model='gemma3:4b',
            messages=messages,
            stream=True,
        )
        for chunk in stream:
            yield chunk['message']['content']
    except Exception as e:
        yield f"Error connecting to Ollama: {e}"

# App title
st.title("MCP Chatbot")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("What is your question?"):
    # Add user message to chat history and display it
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        response = st.write_stream(generate_ollama_response(st.session_state.messages))
    
    # Add the final assistant response to the chat history
    st.session_state.messages.append({"role": "assistant", "content": response})