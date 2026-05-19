# LLM Stock Screener

A simple LangGraph-based AI agent that uses a local Ollama LLM to call a Yahoo Finance stock screener tool and return selected stock market results.

## Features

- Local LLM integration with Ollama
- LangGraph workflow with tool-calling support
- Yahoo Finance predefined stock screeners
- Supports queries such as:
  - aggressive small caps
  - day gainers
  - day losers
  - growth technology stocks
  - most active stocks
  - small-cap gainers
  - undervalued growth stocks
- Saves screener results to `output.json`
- Interactive command-line chatbot

## Technologies Used

- Python
- LangGraph
- LangChain
- Ollama
- yfinance
- Colorama

## Project Structure

```text
.
├── main.py
├── tool.py
├── output.json
└── README.md
```
## Installation
pip install langgraph langchain langchain-ollama yfinance colorama

Make sure Ollama is installed and the model is available:

ollama pull qwen2.5:14b
## Usage

#### Run the main file:

python main.py

#### Then enter a prompt such as:

bring me a list of aggressive small caps
## How It Works

The project creates a LangGraph chatbot that connects a local Ollama model with a custom stock screener tool. The tool uses Yahoo Finance predefined screener queries and returns selected stock information such as symbol, exchange, bid, ask, 52-week high/low, dividend yield, and analyst rating.

## Author

Mohammadreza Gharahgozlee
GitHub:https://github.com/rezagharahgozli