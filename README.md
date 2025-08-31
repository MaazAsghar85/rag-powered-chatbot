
# RAG Chatbot

This project is a Docker-composed Retrieval-Augmented Generation (RAG) chatbot designed to provide intelligent responses based on your document collection. It uses the OpenAI API to generate responses and is containerized with Docker for streamlined setup and deployment. The Docker Compose configuration simplifies the process of setting up multiple services, including the Flask API and Streamlit interface, which work together seamlessly.

## Features

- **Document-Based Q&A**: Ask questions about any documents in your vector database
- **RAG Technology**: Uses Retrieval-Augmented Generation for accurate, context-aware responses
- **Vector Database**: Chroma vector store with OpenAI embeddings
- **Web Interface**: Streamlit-based chat interface
- **REST API**: Flask backend for programmatic access
- **Docker Containerization**: Easy deployment and scaling
- **Multi-Mode Operation**: Support for different operational modes

## Prerequisites

- **Docker**: Ensure Docker is installed on your system. Refer to the [Docker installation guide](https://docs.docker.com/get-docker/) if needed.
- **Docker Compose**: Required for managing multiple containers. You can refer to the [Docker Compose installation guide](https://docs.docker.com/compose/install/) if necessary.
- **WSL Terminal for Windows Users**: For Windows users, it is recommended to use the WSL terminal to ensure compatibility with Docker commands.
- **OpenAI API Key**: Required to access OpenAI's language models.

## Getting Started

1. Clone the repository to your local machine:
   ```bash
   git clone https://github.com/MaazAsghar85/rag-powered-chatbot.git
   ```

2. Navigate to the main project directory:
   ```bash
   cd rag-powered-chatbot/chat_bot-main
   ```

3. **Configure Environment Variables**:
   - Copy the example environment file and create your own `.env` file:
     ```bash
     cp env.example .env
     ```
   - Edit the `.env` file in the `chat_bot-main` directory and add your OpenAI API key:
     ```plaintext
     OPENAI_API_KEY=YOUR_OPENAI_API_KEY
     MODE=init
     STREAMLIT_PORT=8501
     FLASK_PORT=5000
     ```
   - **Important**: The `.env` file should be placed in the `chat_bot-main` directory, not in the root project directory.

4. **Add Your Documents**:
   - Place your text documents in the `data/` directory
   - The system will automatically process and vectorize them during initialization
   - **Note**: The `data/` directory contains a `.gitkeep` file to preserve the folder structure. You can delete this file once you add your documents.

## Project Setup

You'll need to use two terminals for the setup and operation of this chatbot.

### Terminal 1

1. Go to the project directory:
   ```bash
   cd rag-powered-chatbot/chat_bot-main
   ```

2. Use Docker Compose to build and start the services:
   ```bash
   docker-compose build
   docker-compose up
   ```

### Terminal 2

1. Open a terminal (Windows users should use the WSL terminal for compatibility).

2. Go to the project directory:
   ```bash
   cd rag-powered-chatbot/chat_bot-main
   ```
3. Set executable permissions for `c.sh` and start it:
   ```bash
   chmod +x c.sh
   ./c.sh
   ```

## Changing Modes

By default, the mode is set to `init`. You can change the mode in two ways:

1. **Edit the .env File**: Open the `.env` file and update the `MODE` variable to one of the supported modes:
   ```plaintext
   MODE=init
   ```
   Supported modes are:
   - `init` - Processes documents and starts the API server
   - `rag` - Creates Vector Database from documents
   - `api` - Starts Flask Server (assumes database already exists)

2. **Specify the Mode with Docker Compose Command**: Alternatively, you can set the mode directly in the command line when running Docker Compose:
   ```bash
   MODE=api docker-compose up
   ```

This flexibility allows you to easily switch between different operational modes as needed.

## Usage

### Web Interface
- Access the chatbot through the Streamlit interface at `http://localhost:8501`
- Enter your OpenAI API key when prompted
- Start asking questions about your documents

### API Access
- The Flask API is available at `http://localhost:5000`
- Send POST requests to `/chat` endpoint with:
  ```json
  {
    "query": "Your question here",
    "api_key": "your_openai_api_key"
  }
  ```

## Architecture

- **Frontend**: Streamlit web interface
- **Backend**: Flask REST API
- **RAG Engine**: LangChain with OpenAI GPT-4o-mini
- **Vector Database**: Chroma with OpenAI embeddings
- **Document Processing**: RecursiveCharacterTextSplitter
- **Containerization**: Docker with multi-stage builds

## Customization

### Adding New Documents
1. Place new text files in `data/`
2. Restart with `MODE=rag` to reprocess documents
3. Or use `MODE=init` to process and start the server

### Modifying the RAG System
- Edit `services/chatbot_services.py` to modify the RAG logic
- Adjust `services/documet_to_db.py` for different document processing
- Update the system prompt in `chatbot_services.py` for different personas

## Running the Chatbot

After following the setup instructions, the chatbot should be up and running. Access the chatbot and interact with it as per the configured endpoints or user interface setup.

---

## License

This project is licensed under the MIT License - see the LICENSE file for details.

---