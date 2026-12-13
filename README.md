
# 🌐 FluentAI

## 🚀 Live Demo

Try FluentAI online:

[Launch FluentAI](https://efm3mshlus8xbdzmksti2t.streamlit.app)

### AI-Powered English Writing Assistant

FluentAI is an AI-powered English learning application
that helps users improve their grammar, vocabulary,
and natural English expressions through personalized
AI feedback.

## Features

- AI-powered grammar correction
- Natural English expression recommendations
- Detailed explanations in Korean
- Word and character count analysis
- Persistent analysis history using JSON
- Interactive web interface
- Secure API key management

## Tech Stack

- Python
- Google Gemini API
- Streamlit
- JSON
- python-dotenv
- Git & GitHub

## Project Architecture

FluentAI uses a modular architecture to separate
the user interface, AI processing, text analysis,
and data storage.

| File | Description |
| --- | --- |
| app.py | Web application interface |
| main.py | Command-line interface |
| analyzer.py | Text analysis module |
| ai_engine.py | Gemini AI integration |
| storage.py | JSON data management |
| requirements.txt | Project dependencies |
| .streamlit/config.toml | UI theme configuration |

## Getting Started

### 1. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 2. Configure your API key

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_api_key_here
```

Get your API key from Google AI Studio:
https://aistudio.google.com/

### 3. Run the application

```bash
python -m streamlit run app.py
```

Open http://localhost:8501 in your browser.

### 4. Run the command-line version

```bash
python main.py
```

## Security and Limitations

- API keys are managed through environment variables.
- Private credentials and local history are excluded
  from Git tracking.
- AI-generated feedback may contain inaccuracies.
- API usage is subject to Gemini's rate limits.
- The current version is designed for local,
  single-user use.

## Future Improvements

- User authentication
- Personalized learning dashboard
- Vocabulary management
- User-specific analysis history
- Cloud database integration
- Public web deployment

## Version

v1.0.0 — December 2026

## Motivation

FluentAI was created to combine my interest in
English learning and artificial intelligence
with practical software engineering experience.

This project represents my first step toward
building independent AI-powered products.
