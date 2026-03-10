# Intelligent Customer Support Chatbot

A complete, runnable customer support chatbot with NLP-based intent matching, built with Flask and pure Python (TF-IDF-style bag-of-words + cosine similarity).

## Project Structure

```
5k-2/
├── app.py              # Flask backend
├── chatbot.py          # NLP intent matching logic
├── intents.json        # Intent definitions and responses
├── requirements.txt    # Python dependencies
├── README.md           # This file
├── templates/
│   └── index.html      # Chat interface
└── static/
    ├── style.css       # Chat UI styles
    └── script.js       # Chat interaction logic
```

## Installation

1. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   # source venv/bin/activate   # macOS/Linux
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Run the Project

```bash
python app.py
```

Then open your browser and go to: **http://127.0.0.1:5000**

## Example Intents for Testing

| Intent            | Example User Inputs                          |
|-------------------|----------------------------------------------|
| Greeting          | hi, hello, hey, good morning                 |
| Product Inquiry   | what products do you have, tell me about products |
| Order Status      | where is my order, track my order            |
| Refund Policy     | refund policy, how do I get a refund         |
| Technical Support | technical support, product not working       |
| Goodbye           | bye, goodbye, thanks bye                     |

### Sample Conversation

- **You:** Hi  
  **Bot:** Hello! Welcome to our customer support. How can I help you today?

- **You:** What's your refund policy?  
  **Bot:** We offer a 30-day money-back guarantee...

- **You:** Where is my order?  
  **Bot:** To check your order status, please provide your order number...

## Features

- Predefined intents: greeting, product inquiry, order status, refund policy, technical support
- Input preprocessing (lowercase, punctuation removal)
- NLP-based intent matching using TF-IDF and cosine similarity
- Conversational UI with chat bubbles
- Typing indicator while bot responds
- Auto-scroll and Enter-to-send
- Fallback for unknown questions
