# Gemini Chatbot

Gemini Chatbot is a Streamlit-based web application that provides an interactive chat interface powered by Google's Gemini Pro generative AI model.

## Features

- Chat with the Gemini AI model in real-time.
- Dark theme user interface for comfortable usage.
- Displays chat history during the session.

## Installation

1. Clone the repository or download the project files.

2. Install the required Python packages using pip:

```
pip install -r requirements.txt
```

## Usage

Run the Streamlit app with the following command:

```
streamlit run app.py
```

This will start the app locally and open it in your default web browser.

### Running index.html

You can also open the `index.html` file directly in your web browser. Simply double-click the file or open it via your browser's "Open File" option to view the static webpage.

## Configuration

The app uses the Google Generative AI API. Make sure to configure your API key in `app.py`:

```python
genai.configure(api_key="YOUR_API_KEY")
```

Replace `"YOUR_API_KEY"` with your actual API key.

## License

This project is provided as-is without any warranty.