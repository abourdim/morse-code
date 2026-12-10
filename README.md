# 📡 Morse Kids Lab — v1.2

> **بِسْمِ ٱللَّٰهِ ٱلرَّحْمَـٰنِ ٱلرَّحِيمِ**

A fun, educational web app that teaches **Morse Code** to kids (ages 8–15) with real **micro:bit BLE** connectivity, audio synthesis, interactive challenges, and multi-language support.

**Workshop DIY** · Privacy-first · Local-first · Islam-friendly

---

## ✨ Features

| Module | Description |
|--------|-------------|
| 📚 **Learn** | Interactive Morse alphabet chart — click any letter to hear it |
| ✏️ **Encode** | Text → Morse encoder with visual lamp flasher and audio |
| 🔍 **Decode** | Morse → Text decoder with live conversion |
| 👆 **Tap Lab** | Tap/press button to send Morse (short=dot, long=dash) with waveform |
| 🔊 **Listen** | Audio playback with frequency/speed controls and visual timeline |
| 🤖 **micro:bit Lab** | Real BLE connection + SVG simulator with 5×5 LED matrix |
| 🏆 **Challenge** | 4 game modes: Letter Quiz, Word Decode, Speed Round, SOS Challenge |
| ❓ **Help** | Glossary, learning path, security/ethics, troubleshooting, floating help button |

### Core Platform Features

- 🌍 **Trilingual** — English, Français, العربية (with full RTL support)
- 🎨 **6 Themes** — Mosque Gold, Zellige Blue, Andalus Green, Space, Jungle, Robot
- 🎓 **3 Skill Levels** — 🟢 Newb · 🔵 Explorer · 🟣 Developer
- 📡 **Real BLE** — Web Bluetooth connection to BBC micro:bit (Nordic UART Service)
- 🔊 **Web Audio API** — Real-time Morse beep generation with adjustable pitch/speed
- 🔒 **Privacy-first** — No server, no tracking, no cookies, 100% local
- ⌨️ **Keyboard Shortcuts** — `1`–`8` tabs, `Space` BLE toggle, `H` help, `Esc` close

---

## 📂 Project Structure

```
morse-kids-lab-v1.2/
├── index.html          ← Main app entry point
├── style.css           ← Themes, layouts, animations
├── script.js           ← All logic: BLE, audio, encoder, challenges
├── favicon.ico         ← App icon
├── apple-touch-icon.png← iOS icon
├── docs.css            ← Style of the documentation pages
├── make_docs.py        ← Builds the HTML pages from the .md files
├── README.md           ← This file (EN); README-fr.md, README-ar.md
├── HOWTO.md            ← Detailed guide (EN); HOWTO-fr.md, HOWTO-ar.md
├── CHANGES.md          ← Version history (EN); CHANGES-fr.md, CHANGES-ar.md
└── *.html              ← HTML version of each document
```

---

## 🚀 Quick Start

### 1. No Installation Required (Simplest)

Just open `index.html` in a modern browser. That's it!

```bash
# Double-click index.html
# OR open via terminal:
open index.html        # macOS
xdg-open index.html    # Linux
start index.html       # Windows
```

### 2. Local Server (Recommended for BLE)

Web Bluetooth requires HTTPS or localhost:

```bash
# Python
python3 -m http.server 8000

# Node.js
npx serve .

# PHP
php -S localhost:8000
```

Then visit: **http://localhost:8000**

### 3. micro:bit Setup (Optional)

1. Connect your BBC micro:bit V2 via USB
2. Copy the MicroPython firmware from the micro:bit tab in the app
3. Flash it using [python.microbit.org](https://python.microbit.org)
4. Open the app in Chrome/Edge → micro:bit tab → Click **Connect**

---

## 🌐 Browser Compatibility

| Browser | Web Audio | BLE | Full Support |
|---------|-----------|-----|-------------|
| Chrome (Desktop) | ✅ | ✅ | ✅ |
| Chrome (Android) | ✅ | ✅ | ✅ |
| Edge | ✅ | ✅ | ✅ |
| Firefox | ✅ | ❌ | Partial |
| Safari | ✅ | ❌ | Partial |
| Safari (iOS) | ✅ | ❌ | Partial |

> **BLE requires Chrome or Edge.** All other features work in any modern browser.

---

## 🎓 Educational Topics Covered

- Morse Code encoding/decoding
- Binary-like signaling systems
- Encoding vs. encryption (cybersecurity concept!)
- BLE (Bluetooth Low Energy) communication
- Nordic UART Service protocol
- IoT device communication
- Web Audio API synthesis
- Signal timing (WPM, Farnsworth)
- Maritime SOS history
- Defensive IoT security mindset

---

## 🔒 Security & Ethics

- **Morse is encoding, NOT encryption** — the app teaches this critical cybersecurity distinction
- **BLE is short-range (~10m)** — teaches physical security concepts
- **Browser consent** — Web Bluetooth always asks permission before connecting
- **No data transmitted** — everything stays on your device
- **Respectful communication** — even in code!

---

## 🕌 Cultural Values

- Bismillah header (discreet, centered)
- Islamic geometric patterns and calligraphy-inspired UI
- Clean, respectful tone with no vulgar humor
- No violence, no occult themes
- Boy-friendly but fully inclusive
- Privacy-first design philosophy

---

## 📖 Documentation

| Document | Description |
|----------|-------------|
| [README.html](README.html) | This file in HTML format |
| [HOWTO.html](HOWTO.html) | Step-by-step installation, usage, and micro:bit guide |
| [CHANGES.html](CHANGES.html) | Full version history |

Also in French: [README-fr.html](README-fr.html) · [HOWTO-fr.html](HOWTO-fr.html) · [CHANGES-fr.html](CHANGES-fr.html)
and Arabic: [README-ar.html](README-ar.html) · [HOWTO-ar.html](HOWTO-ar.html) · [CHANGES-ar.html](CHANGES-ar.html)

---

## 🛠️ Tech Stack

- **Pure HTML5 + CSS3 + Vanilla JS** — zero dependencies
- **Web Audio API** — real-time oscillator-based beep synthesis
- **Web Bluetooth API** — direct BLE GATT communication
- **CSS Custom Properties** — 6-theme system with instant switching
- **SVG** — micro:bit board simulator with interactive LED matrix
- **LocalStorage** — challenge scores persistence only

---

## 📜 License

Educational use. Part of the **Workshop DIY** project.

---

## 🤲 Credits

Built with ❤️ for young learners everywhere.

> *"The seeking of knowledge is obligatory for every Muslim."* — Prophet Muhammad ﷺ
