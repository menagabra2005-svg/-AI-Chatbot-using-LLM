# 🤖 AI Chatbot — Arabic Conversational Assistant

A simple, powerful Arabic-language chatbot built with **Streamlit** and powered by **LLaMA 3.3 70B** via the Groq API.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.x-red?logo=streamlit)
![Groq](https://img.shields.io/badge/Groq-LLaMA%203.3%2070B-orange)
![License](https://img.shields.io/badge/License-MIT-green)

---

## ✨ Features

- 💬 Full Arabic conversation support
- 🧠 Powered by LLaMA 3.3 70B (fast & free via Groq)
- 🗂️ Persistent chat history within session
- ⚡ Real-time streaming responses
- 🖥️ Clean, minimal UI via Streamlit

---

## 📸 Demo

> _Add a screenshot or GIF of your app here_

---

## 🚀 Getting Started

### Prerequisites

- Python 3.9+
- A free [Groq API key](https://console.groq.com/)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/ai-chatbot.git
cd ai-chatbot

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up your environment variables
cp .env.example .env
# Edit .env and add your Groq API key
```

### Running the App

```bash
streamlit run app.py
```

Then open your browser at `http://localhost:8501`

---

## ⚙️ Configuration

Create a `.env` file based on `.env.example`:

```
GROQ_API_KEY=your_groq_api_key_here
```

> ⚠️ **Never commit your real API key to GitHub.** The `.gitignore` and `.env.example` files are set up to keep it safe.

---

## 📁 Project Structure

```
ai-chatbot/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template
├── .gitignore          # Files to exclude from Git
└── README.md           # Project documentation
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| [Streamlit](https://streamlit.io/) | Web UI framework |
| [Groq](https://groq.com/) | LLM inference API |
| [LLaMA 3.3 70B](https://huggingface.co/meta-llama) | Language model |

---

## 🤝 Contributing

Contributions are welcome! Please open an issue or submit a pull request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 👤 Author

**Your Name**
- GitHub: [@YOUR_USERNAME](https://github.com/YOUR_USERNAME)
