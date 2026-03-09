# JUNE: Autonomous AI Assistant

![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![Playwright](https://img.shields.io/badge/tested_with-playwright-2EAD33.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=flat&logo=fastapi)

JUNE is a powerful, extensible, and autonomous AI assistant powered by a multi-agent architecture. It seamlessly bridges cutting-edge Large Language Models (LLMs) with your daily digital workflows, empowering you to manage emails, schedule calendar events, browse the web, send WhatsApp messages, and control your local system—all via a unified natural language CLI or Voice interface.

---

## 📸 Demo

*(Placeholder: Add a GIF here showing JUNE's rich terminal interface seamlessly routing a complex user request to the appropriate agent, or a screenshot of the CLI in action.)*

---

## ✨ Features

- **🧠 Intelligent LLM Routing:** Automatically selects the most capable model (Anthropic, OpenAI, Gemini, Perplexity) based on the task complexity and domain.
- **🗣️ Voice & Text Interfaces:** Interact intuitively using the rich CLI terminal, or go hands-free with state-of-the-art Speech-to-Text (Whisper) and Text-to-Speech integration.
- **🕵️ Specialized Autonomous Agents:** Modular agent architecture tailored for specific workflows:
  - `Browser Agent`: Headless web browsing, data extraction, and interaction via Playwright.
  - `Calendar & Email Agents`: Deep, secure integration with Google Workspace via OAuth.
  - `WhatsApp Agent`: Automated messaging using Twilio and PyWhatKit.
  - `File & System Agents`: Local file management and secure system command execution.
  - `Task Agent`: Persistent task tracking, planning, and management.
- **🔒 Secure Credential Management:** Built-in encrypted `api_key_manager` keeps your sensitive API tokens and OAuth `pickle` credentials safe.
- **🔌 REST API Backend:** Includes a FastAPI server to expose JUNE's orchestration capabilities to external frontends or integrations.
- **📚 Vector Memory:** Integrates ChromaDB for long-term semantic memory and context retrieval.

---

## 🛠️ Tech Stack

- **Core Language:** Python 3.10+
- **LLM Integrations:** `anthropic`, `openai`, `google-generativeai`
- **Web Automation:** `playwright`
- **Google Integrations:** `google-auth-oauthlib`, `google-api-python-client`
- **Voice & Audio:** `SpeechRecognition`, `openai-whisper`, `pyttsx3`
- **Communications:** `twilio`, `pywhatkit`
- **Vector Database:** `chromadb`
- **API Server:** `fastapi`, `uvicorn`
- **Terminal UI:** `rich`

---

## 📂 Project Structure

```text
JUNE/
├── agents/             # Specialized autonomous agents (browser, calendar, email, etc.)
├── api/                # FastAPI application and REST endpoints
├── api_key_manager/    # Encryption and secure management for sensitive API keys
├── browser_control/    # Playwright wrapper and web interaction utilities
├── core/               # Orchestrator and core event loop logic
├── llm_router/         # Intelligent routing logic for LLM selection
├── tests/              # Asynchronous (IsolatedAsyncioTestCase) and sync unit tests
├── ui/                 # Rich CLI terminal interface module
├── voice/              # STT (Whisper) and TTS components
├── .env.example        # Template for necessary environment variables
├── main.py             # Main application entry point
├── requirements.txt    # Python package dependencies
└── setup.sh            # Automated setup and installation bash script
```

---

## 📋 Prerequisites

Before installing JUNE, ensure your system has the following installed:
- **Python 3.10** or higher
- **Git**
- **Google Cloud Console Project** *(Optional but recommended)*: Required for Gmail and Calendar functionality. You must configure an OAuth 2.0 Client ID.

---

## 🚀 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/JUNE.git
   cd JUNE
   ```

2. **Run the automated setup script:**
   The `setup.sh` script automatically creates a virtual environment, installs Python dependencies, downloads Playwright browsers, and prepares your `.env` file.
   ```bash
   chmod +x setup.sh
   ./setup.sh
   ```

3. **Configure your environment:**
   Open the newly generated `.env` file in the root directory and add your required API keys (see the Environment Variables section below).

---

## 💻 Usage

To start JUNE in interactive CLI mode, simply activate your virtual environment and run the main entry point:

```bash
source june_env/bin/activate
python3 main.py
```

**Example Interaction:**
```text
🤖 JUNE is online. How can I help?
> Please schedule a team sync for tomorrow at 2 PM and send a WhatsApp message to John to let him know.
```

*Behind the scenes:* JUNE's `Orchestrator` analyzes the request, routes the scheduling task to the `Calendar Agent` (triggering an OAuth flow if it's the first time), and hands off the notification task to the `WhatsApp Agent`.

---

## ⚙️ Environment Variables

Configure these values in your `.env` file. JUNE requires at least one primary LLM provider key to function correctly.

| Variable | Description | Example Value |
| :--- | :--- | :--- |
| `ANTHROPIC_API_KEY` | API key for Claude models | `sk-ant-...` |
| `OPENAI_API_KEY` | API key for GPT models and Whisper | `sk-...` |
| `GEMINI_API_KEY` | API key for Google Gemini | `AIza...` |
| `PERPLEXITY_API_KEY` | API key for Perplexity Search | `pplx-...` |
| `TWILIO_ACCOUNT_SID` | (Optional) Twilio Account ID for WhatsApp | `AC...` |
| `TWILIO_AUTH_TOKEN` | (Optional) Twilio Auth Token | `...` |
| `TWILIO_WHATSAPP_FROM` | (Optional) Registered Twilio sender number | `+14155238886` |

---

## 🧪 Testing

JUNE utilizes the built-in `unittest` framework, leveraging `unittest.IsolatedAsyncioTestCase` to safely evaluate asynchronous agents and the core orchestrator without blocking the event loop.

To run the complete test suite:
```bash
python3 -m unittest discover JUNE/tests
```

---

## 🤝 Contributing

Contributions, issues, and feature requests are highly welcome! To contribute:

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Ensure all unit tests pass (`python3 -m unittest discover JUNE/tests`)
5. Push to your branch (`git push origin feature/AmazingFeature`)
6. Open a Pull Request

---

## 📄 License

This project is open-sourced software licensed under the [MIT License](LICENSE).

---

## 🙏 Acknowledgements

- Built with modern Python tooling including [FastAPI](https://fastapi.tiangolo.com/), [Playwright](https://playwright.dev/), and [Rich](https://rich.readthedocs.io/).
- Powered by industry-leading LLMs from [Anthropic](https://www.anthropic.com/), [OpenAI](https://openai.com/), and [Google DeepMind](https://deepmind.google/technologies/gemini/).
- Voice transcription capabilities gracefully handled by [OpenAI Whisper](https://github.com/openai/whisper).
