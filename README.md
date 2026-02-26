# LangChain + Ollama Example

This repository demonstrates how to use [LangChain](https://python.langchain.com/) with [Ollama](https://ollama.com/) to run local large language models (LLMs) from Python. The example summarizes information about a person using a prompt template and a local Ollama model.

## What is LangChain?
LangChain is a framework for developing applications powered by language models. It provides tools for prompt management, chaining LLM calls, and integrating with various LLM providers.

## What is Ollama?
Ollama is a tool that lets you run open-source LLMs locally on your machine. It provides a simple API and command-line interface to download, manage, and interact with models like Llama 2, Mistral, Gemma, and more.

## How to Set Up Ollama and a Local Model

1. **Install Ollama**
   - Download and install Ollama from [the official website](https://ollama.com/download) for your operating system.
   - Start the Ollama service (it usually runs automatically after installation).

2. **Install a Model Locally**
   - Open a terminal (outside your Python virtual environment) and run:
     ```
     ollama pull gemma:2b
     ```
     Replace `gemma:2b` with any other supported model if you prefer.
   - You can list installed models with:
     ```
     ollama list
     ```

3. **Verify Ollama is Running**
   - Make sure the Ollama service is running. You can test with:
     ```
     ollama run gemma:2b
     ```

## Project Structure

- `main.py`: Example script that uses LangChain and Ollama to summarize information about Michael Jordan. It uses a prompt template and sends the request to a local Ollama model.
- `pyproject.toml`: Project dependencies and configuration.
- `README.md`: This documentation file.

## How the Example Works

- Loads environment variables with `dotenv` (if needed).
- Defines a prompt template for summarizing a person's information.
- Uses `langchain_ollama.ChatOllama` to connect to the local Ollama server and specify the model (e.g., `gemma:2b`).
- Chains the prompt and the model, then invokes the chain with the information to summarize.
- Prints the summary and two interesting facts about the person.

## Requirements

- Python 3.8+
- [LangChain](https://python.langchain.com/)
- [langchain-ollama](https://python.langchain.com/docs/integrations/llms/ollama)
- [python-dotenv](https://pypi.org/project/python-dotenv/)
- [Ollama](https://ollama.com/) (installed and running locally)

Install Python dependencies with:
```bash
pip install -r requirements.txt
```

## Usage

1. Make sure Ollama is running and you have pulled a model (e.g., `gemma:2b`).
2. Update the `model` parameter in `main.py` to match the model you have installed (e.g., `model="gemma:2b"`).
3. Run the script:
   ```bash
   python main.py
   ```

You should see a summary of Michael Jordan and two interesting facts printed to the console.

---

Feel free to modify the prompt or input data in `main.py` to experiment with other use cases!
