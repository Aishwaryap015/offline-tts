# Offline Text-to-Speech (TTS)

A cross-platform offline text-to-speech app using `pyttsx3`.

### Works on:
- Ubuntu (eSpeak)
- Windows (SAPI5)
- macOS (NSSpeechSynthesizer)

---

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt





🗣️ Offline Text-to-Speech (TTS)

A cross-platform, 100% offline Text-to-Speech (TTS) app written in Python using pyttsx3

Works seamlessly on:

🐧 Ubuntu / Linux (using eSpeak)

🪟 Windows (using SAPI5)

🍎 macOS (using NSSpeechSynthesizer)

No internet connection required — fully local speech synthesis.

⚡️ Quick Start (2-Minute Setup)

🧭 Works on Ubuntu, Windows, and macOS
Copy-paste these commands step-by-step 👇

1️⃣ Clone this repo
git clone https://github.com/YOUR_USERNAME/offline-tts.git
cd offline-tts

2️⃣ Create a virtual environment

Linux / macOS
python3 -m venv venv
source venv/bin/activate

Windows (PowerShell)
python -m venv venv
.\venv\Scripts\activate

3️⃣ Install dependencies
pip install -r requirements.txt

(If the file doesn’t exist yet, create one with this line:)
pyttsx3


4️⃣ (Linux only) Install voice engine
sudo apt update
sudo apt install -y espeak alsa-utils sox

5️⃣ Run the program 🎙️

Speak instantly:
python tts_cli.py --text "Hello, this is your offline voice!"

Save to file: python tts_cli.py --text "Saving to file" --output hello.wav

List voices: python tts_cli.py --list-voices

Done ✅ Your offline TTS system is live!

📦 Features

✅ Works completely offline
✅ Supports Windows, macOS, and Linux
✅ Can speak text aloud or save to audio files
✅ Lets you list and choose voices
✅ Lightweight — no heavy ML models required
✅ Simple to extend (GUI or batch conversion later)

| Component              | Description                    |
| ---------------------- | ------------------------------ |
| 🐍 Python 3.8+         | Installed on your system       |
| 💬 `pyttsx3`           | Python library for offline TTS |
| 🔈 eSpeak (Linux only) | For voice output               |
| 🧰 Git                 | To clone/upload the project    |

🚀 Usage Examples
🗣️ Speak text directly
python tts_cli.py --text "Hello world, I am speaking offline!"

📁 Read text from a file 
python tts_cli.py --text-file notes.txt

💾 Save to an audio file
python tts_cli.py --text "This will be saved" --output output.wav

🗣️ List available voices
python tts_cli.py --list-voices

Use a specific voice by index: python tts_cli.py --text "Different voice" --voice 1

📂 Project Structure 
offline-tts/
├── tts_cli.py           # Main TTS program
├── requirements.txt     # Dependencies
├── README.md            # Documentation
├── .gitignore           # Ignore venv and system files
└── venv/                # Virtual environment (ignored by git)

💻 Cross-Platform Notes

| Platform           | Engine Used | Notes                        |
| ------------------ | ----------- | ---------------------------- |
| **Ubuntu / Linux** | `espeak`    | Requires `espeak` package    |
| **Windows**        | `sapi5`     | Uses built-in Windows voices |
| **macOS**          | `nsss`      | Uses built-in macOS voices   |

☁️ Uploading to GitHub
Initialize git:
 git init
git add .
git commit -m "Initial offline TTS project"

Create a new repo on GitHub 

git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/offline-tts.git
git push -u origin main

✅ Your project is now live on GitHub!

🧠 Troubleshooting

| Issue                        | Solution                                                      |
| ---------------------------- | ------------------------------------------------------------- |
| 🔇 No sound on Linux         | Run `espeak "hello"` to test eSpeak.                          |
| 🚫 “No module named pyttsx3” | Install inside your venv: `pip install pyttsx3`.              |
| ❌ “Permission denied”        | On Linux/macOS: `chmod +x tts_cli.py`.                        |
| 🗣️ Voice not changing       | Some OSes have limited voice options — check `--list-voices`. |


🧩 Future Enhancements

🎛️ Add GUI using Tkinter or PyQt

🧠 Add multiple language voices

📦 Package as .exe or .app

🧾 Convert text files in bulk

🤝 Contributing

Fork this repository

Create a new branch: git checkout -b feature/your-feature

Commit: git commit -m "Add some feature"

Push: git push origin feature/your-feature

Create a Pull Request

💬 Author

Aishwarya Priydarshni
📧 pdarshniaishwarya@gmail.com