# MCP Chatbot UI

This folder contains the user interface for the MCP Chatbot, built with Streamlit.

## Setup and Installation

To run the UI, you'll need to have Python installed on your system. Then, follow these steps:

1.  **Create a Python virtual environment:**

    Open your terminal, navigate to this `UI` directory, and run the following command to create a virtual environment named `venv`:

    ```bash
    python -m venv venv
    ```

2.  **Activate the virtual environment:**

    *   **On Windows:**

        ```bash
        .\venv\Scripts\activate
        ```

    *   **On macOS and Linux:**

        ```bash
        source venv/bin/activate
        ```

3.  **Install the required packages:**

    With the virtual environment activated, install the necessary Python packages by running:

    ```bash
    pip install streamlit ollama
    ```

## Running the UI

Once you have installed the required packages, you can run the UI by executing the following command in your terminal (make sure you are in the `UI` directory and your virtual environment is activated):

```bash
streamlit run app.py
```

This will start the Streamlit application. Your web browser should open a new tab with the chatbot UI.

## URL

When you run the application, Streamlit will typically open it at the following URL:

[http://localhost:8501](http://localhost:8501)

If this port is already in use, Streamlit will automatically choose a different one and display the correct URL in your terminal.

## Backend Connection

This version of the UI connects directly to a local Ollama instance. Make sure your Ollama server is running and the `gemma3:4b` model is available.