# 🤖 JARVIS – Your Personal Voice Assistant

**A voice-controlled Python assistant that listens, understands, and responds to your commands.**

Jarvis is a Python-based voice assistant designed to make everyday tasks easier through voice interaction. From opening your favourite websites to playing music and answering general questions using OpenAI, Jarvis brings multiple functionalities together in one simple project.

## ✨ Features

- 🎙️ **Voice Activation** – Activate Jarvis using the wake word "Jarvis".
- 🌐 **Website Navigation** – Open Google, YouTube, Facebook, Instagram, LinkedIn and GitHub through voice commands.
- 🎵 **Music Player** – Play your favourite songs using predefined music links.
- 📰 **News Access** – Open the configured YouTube news source.
- 🧠 **AI-Powered Responses** – Ask general questions and get responses through the OpenAI API.
- 🔊 **Voice Output** – Jarvis speaks its responses using text-to-speech.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| SpeechRecognition | Voice input |
| PyAudio | Microphone access |
| pyttsx3 | Text-to-speech |
| OpenAI API | AI-powered responses |
| Webbrowser | Opening websites and music links |

## 📁 Project Structure

```text
Jarvis/
│
├── main.py
├── musicLibrary.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/ChiragRewaliya336/Jarvis-Agent
```

### 2. Navigate to the project folder

```bash
cd Jarvis-Agent
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the assistant

```bash
python main.py
```

## 🔑 OpenAI API Setup

Jarvis uses the OpenAI API to handle commands that are not covered by its predefined functions.

- Get your API key from the [OpenAI Developer Platform](https://platform.openai.com/api-keys).
- Enter your own API key when prompted during startup.
- API usage may incur separate charges.

**Security:** Never share or upload your personal API key to GitHub.

## 💬 Example Voice Commands

| Say this | Jarvis action |
|---|---|
| Jarvis, open Google | Opens Google |
| Jarvis, open YouTube | Opens YouTube |
| Jarvis, play Forever | Plays the configured song |
| Jarvis, news | Opens the configured news video |
| Jarvis, what is Python? | Gets an AI-generated response |

## 🚀 Future Improvements

- Add more voice-controlled operations.
- Improve conversation handling.
- Add weather and other useful features.
- Introduce more automation capabilities.

## 👨‍💻 Author

**Chirag**

Developed as a personal Python project while exploring voice recognition, automation, and AI integration.

---

⭐ If you find this project interesting, consider giving it a star!