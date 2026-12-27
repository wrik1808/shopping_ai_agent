# ShoppingGPT

<p align="center">
  <img src="public/shoppinggpt_logo.png" alt="ShoppingGPT logo" width="180">
</p>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Inter&weight=600&size=22&pause=1000&color=6C63FF&center=true&vCenter=true&width=600&lines=Your+AI+shopping+assistant;Find+products+with+natural+language;Ask+questions+about+store+policies" alt="Animated introduction">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-blue?logo=python" alt="Python 3.12">
  <img src="https://img.shields.io/badge/Flask-3.0-black?logo=flask" alt="Flask">
  <img src="https://img.shields.io/badge/AI-Google%20Gemini-4285F4?logo=google" alt="Google Gemini">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT License">
</p>

ShoppingGPT is a web-based shopping assistant for a fashion store. Ask questions in everyday language to find products, learn about store policies, or have a casual conversation.

## What it can do

- **Search products:** Ask about product names, prices, colors, sizes, materials, brands, or stock.
- **Answer policy questions:** Look up relevant information from the store's policy documents.
- **Chat naturally:** Route general conversation separately from shopping questions.
- **Use the included data:** Product information is stored in SQLite, and policy information is indexed for search.

## Screenshots

<p align="center">
  <img src="public/interface.png" alt="ShoppingGPT chat interface" width="720">
</p>

<p align="center">
  <img src="public/product_search.png" alt="ShoppingGPT product search example" width="720">
</p>

<p align="center">
  <img src="public/chitchat_example.png" alt="ShoppingGPT conversation example" width="720">
</p>

## How it works

1. The Flask web app receives your message.
2. A local semantic router decides whether the message is shopping-related or general conversation.
3. The shopping assistant can use product search and policy search tools.
4. Google Gemini generates a response using the relevant information.

### Main technologies

| Component | Technology |
| --- | --- |
| Web application | Flask |
| Language model | Google Gemini through LangChain |
| Product data | SQLite |
| Policy search | FAISS |
| Message routing | Semantic Router with TF-IDF |

## Requirements

- Python 3.12
- A Google AI API key for chat and search features
- Internet access when installing packages and when using Google's API

## Setup on Windows

Open PowerShell in the project folder and run:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-app.txt
```

If PowerShell prevents environment activation, you can run the app with the virtual environment's Python directly:

```powershell
.\.venv\Scripts\python.exe app.py
```

## Add your API key

1. Copy `.env.example` to a new file named `.env` in the project folder.
2. Open `.env` and add your Google AI API key:

   ```env
   GOOGLE_API_KEY=your_google_ai_api_key
   ```

Get a key from [Google AI Studio](https://aistudio.google.com/apikey). Keep your real key private. Do not commit `.env` or paste your key into source code.

The web page can open without a key, but sending a chat message requires one.

## Run the application

From the project folder, start the Flask server:

```powershell
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

To try the chat endpoint directly, open:

```text
http://127.0.0.1:5000/get?msg=Do%20you%20have%20any%20red%20shirts
```

The endpoint returns a JSON response with the assistant's reply and the selected route. Chat responses require a valid API key.

## Project structure

```text
ShoppingGPT/
├── app.py                       # Flask web application
├── requirements-app.txt         # Dependencies needed by the web app
├── requirements.txt             # Broader project dependencies
├── data/
│   ├── products.db              # SQLite product database
│   ├── policy.txt               # Store policy content
│   └── datastore/               # FAISS policy search index
├── public/                      # Logo and screenshots
├── shoppinggpt/
│   ├── agent.py                 # Shopping assistant
│   ├── chain.py                 # General conversation chain
│   ├── config.py                # Project paths and API configuration
│   ├── router/                  # Message routing
│   └── tool/                    # Product and policy search tools
├── static/                      # CSS
├── templates/                   # HTML templates
└── test/                        # Project tests and examples
```

## Product data

The SQLite database stores product information such as:

- Product code and name
- Material, size, color, brand, and target gender
- Stock quantity and price

The supplied database and policy search index are included in `data/`. The application uses paths relative to the project folder, so it does not depend on a particular drive or username.

## Troubleshooting

- **`GOOGLE_API_KEY` is missing:** Create `.env` from `.env.example` and add your key.
- **Python version problems:** Confirm Python 3.12 is installed with `py -0p`.
- **Package installation problems:** Activate `.venv` and run `python -m pip install -r requirements-app.txt` again.
- **Port 5000 is already in use:** Stop the other local app using that port, then restart ShoppingGPT.
- **API errors:** Check your internet connection, API key, and Google AI account access.

## Privacy and security

- Keep API keys in your local `.env` file.
- `.env` and virtual environments are excluded by `.gitignore`.
- Do not commit real credentials, access tokens, or private customer information.
- The Flask development server is intended for local development, not production hosting.

## License

This project is released under the MIT License. See [LICENSE](LICENSE) for details.
