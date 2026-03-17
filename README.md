# Voice-Assistant
> Autonomous voice-driven orchestrator for desktop control and browser automation.

![language](https://img.shields.io/badge/language-Python-blue) ![license](https://img.shields.io/badge/license-MIT-green) ![last commit](https://img.shields.io/github/last-commit/ayushjhaa1187-spec/Voice-Assistant) ![repo size](https://img.shields.io/github/repo-size/ayushjhaa1187-spec/Voice-Assistant)

> *"The(1) smart(2) home(3) was(4) silent.(5) The(6) keyboard(7) sat(8) dusty.(9) He(10) was(11) tired(12) of(13) clicking,(14) tired(15) of(16) searching.(17) 'June,(18) find(19) the(20) leak(21) in(22) my(23) budget,'(24) he(25) whispered.(26) The(27) browser(28) opened,(29) analyzed,(30) and(31) spoke(32) back(33) the(34) answer.(35) He(36) smiled.(37) The(38) machines(39) listened.(40)"*

## WHAT THIS DOES
JUNE is a sophisticated, agent-driven voice assistant that solves the "Digital Friction" problem. It bridges the gap between human speech and complex technical tasks by combining low-latency speech recognition (Whisper) with autonomous browser control (Playwright) and a multi-agent LLM router. Whether it's managing local files, synthesizing web reports, or controlling desktop applications, JUNE acts as a zero-touch extension of your developer workflow.

## TECH STACK
| Layer | Technology |
| :--- | :--- |
| Core Logic | Python 3.11+ |
| Speech-to-Text | OpenAI Whisper |
| Text-to-Speech | pyttsx3 / OpenAI TTS |
| Browser Engine | Playwright |
| LLM Orchestrator | LangChain / Anthropic / OpenAI |
| UI | FastAPI + Rich (CLI) |

## QUICK START
```bash
# 1. Clone
git clone https://github.com/ayushjhaa1187-spec/Voice-Assistant

# 2. Install
cd JUNE
pip install -r requirements.txt
playwright install

# 3. Run
python main.py
```
Expected output: "🤖 JUNE is online. Listening for 'June'..."

## FEATURES TABLE
| Feature | Why it matters |
| :--- | :--- |
| Voice Orchestrator | Central brain that routes commands to specialized agents based on intent. |
| Browser Agent | Directly interacts with DOM elements to perform complex web research. |
| Hybrid STT | Supports both local Whisper and cloud providers for optimal latency. |
| Model Routing | Dynamically picks between GPT-4o, Claude Opus, and Gemini for tasks. |
| Secure Manager | Encrypted handling of API keys and system credentials via master keys. |

## HOW IT WORKS
```mermaid
graph TD
    User((Voice Input)) --> STT[Speech to Text]
    STT --> Orc[Orchestrator]
    Orc --> Routes{Intent Router}
    Routes --> LLM[Language Model]
    Routes --> Browser[Browser Controller]
    Routes --> Desktop[System Commands]
    LLM & Browser & Desktop --> TTS[Text to Speech]
    TTS --> Output((Voice Output))
```
JUNE operates on a high-speed "Listen-Reason-Act" loop. The core orchestrator receives transcribed text and uses an intent-classifier to delegate tasks. If the user asks for data on a website, the Browser Controller takes over; if they ask for a local file, the System Agent handles it. Every action is summarized and synthesized back to the user in real-time.

## PROJECT STRUCTURE
```
Voice-Assistant/
├── JUNE/
│   ├── agents/          # Specialized sub-agents (File, Web, System)
│   ├── browser_control/ # Playwright-based DOM interaction logic
│   ├── core/            # The main orchestrator and state engine
│   ├── voice/           # STT and TTS implementation layers
│   └── main.py          # Entry point for the assistant
```

## CONFIGURATION
```bash
# JUNE/.env
OPENAI_API_KEY=sk-your_key_here
STT_PROVIDER=openai            # Options: openai, google, whisper
BROWSER_HEADLESS=false          # Set to true for background execution
MASTER_KEY=your_encryption_key # Used for local vault access
```

## ROADMAP
| Feature | Status | Priority |
| :--- | :--- | :--- |
| Voice Engine | ✅ Done | High |
| Global Shortcuts | 🔧 In Progress | Medium |
| Desktop UI | 📋 Planned | Low |

## CONTRIBUTING
We are building a more robust browser control layer and more voice personalities.
1. Fork → 2. Branch (`git checkout -b feat/new-agent`) → 3. PR → 4. Review

## LICENSE + FOOTER
License: MIT
Built by ayushjhaa1187-spec · Give it a ⭐ if it helped you