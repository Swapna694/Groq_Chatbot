# Groq AI Chatbot

## Project Overview
A conversational AI chatbot built using Python and Groq API. It allows users to interact with an LLM, maintain conversation history, and receive responses through streaming.

## Features
- Groq API integration
- Interactive chatbot
- Conversation memory
- Streaming AI responses
- Streamlit web interface
- Clear chat functionality

## Technologies Used
- Python
- Groq API
- LLM (GPT-OSS)
- Streamlit
- Python-dotenv

## Project Structure
```text
groq_chatbot/
├── app.py
├── streamlit_app.py
├── requirements.txt
├── .env
└── .gitignore
```

## Installation

1. Clone the repository:
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate into the project:
```bash
cd groq_chatbot
```

3. Create a virtual environment:
```bash
python -m venv .venv
```

4. Activate it:
```bash
.venv\Scripts\activate
```

5. Install dependencies:
```bash
pip install -r requirements.txt
```

6. Create a `.env` file and add your Groq API key:
```env
GROQ_API_KEY=your_actual_api_key
```

## Run the terminal chatbot
```bash
python app.py
```

## Run the Streamlit application
```bash
streamlit run streamlit_app.py
```

## Learning Outcomes
- Understanding LLM API integration
- Working with environment variables
- Implementing conversation history
- Understanding streaming responses
- Building AI applications using Streamlit