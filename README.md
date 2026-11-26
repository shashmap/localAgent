# Local AI Agent (Restaurant QA Bot)

A local RAG (Retrieval-Augmented Generation) AI agent powered by LangChain, ChromaDB, and local LLMs via Ollama.

## Features
- **Vector Retrieval**: Uses `mxbai-embed-large` embeddings stored in ChromaDB to retrieve relevant reviews from `realistic_restaurant_reviews.csv`.
- **Local LLM**: Answers user queries using Ollama running `llama3.2`.
- **Privacy & Local Execution**: Runs 100% locally with zero cloud API dependencies.

## Prerequisites
1. Install [Ollama](https://ollama.com/)
2. Pull required models:
   ```bash
   ollama pull llama3.2
   ollama pull mxbai-embed-large
   ```

## Setup & Running
1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On Linux/macOS:
   source venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the agent:
   ```bash
   python main.py
   ```
