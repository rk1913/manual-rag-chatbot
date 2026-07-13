# Manual RAG Chatbot

A simple and lightweight CLI-based Retrieval-Augmented Generation (RAG) chatbot using ChromaDB for local vector storage and Gemini's Developer API for generating embeddings and completions.

---

## 🛠️ Project Structure

The project files are organized as follows:

*   **`main.py`**: The interactive CLI application. Start here to chat with your ingested documents.
*   **`ingest.py`**: CLI script to ingest, chunk, embed, and store document text into ChromaDB.
*   **`vectordb.py`**: A wrapper class for interacting with ChromaDB (adding documents, querying, and deleting).
*   **`embedding.py`**: Interacts with the Gemini Embedding API to generate vector representations of text.
*   **`retriever.py`**: Handles finding the most relevant chunks from the vector database for a given user query.
*   **`llm.py`**: Interacts with the Gemini API to get chat completions using custom instructions and contextual data.
*   **`memory.py`**: Maintains conversation history for multi-turn chats.
*   **`prompt.py`**: A utility to structure and format system and user prompts.
*   **`config.py`**: Loads environment variables from the `.env` file.

---

## 🚀 Getting Started

### 📋 Prerequisites

*   Python 3.8 or higher installed.
*   A Gemini API Key (get one from [Google AI Studio](https://aistudio.google.com/)).

### 🔧 Installation

1.  **Clone the Repository**:
    ```bash
    git clone https://github.com/rk1913/manual-rag-chatbot.git
    cd manual-rag-chatbot
    ```

2.  **Set Up a Virtual Environment (Recommended)**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use: venv\Scripts\activate
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure Environment Variables**:
    *   Copy the `.env.example` file to create your own local configuration:
        ```bash
        cp .env.example .env
        ```
    *   Open `.env` and fill in your Gemini API Key:
        ```env
        API_KEY="your_actual_gemini_api_key"
        ```

---

## 💻 Usage

### 1. Ingest Documents
Before chatting, you must ingest the content you want the chatbot to reference.
Run the ingestion script and paste your document text:

```bash
python ingest.py
```

### 2. Run the Chatbot
Start the CLI chat application. The AI chatbot will only answer questions based on the retrieved context:

```bash
python main.py
```

Type `exit` to end the conversation.
