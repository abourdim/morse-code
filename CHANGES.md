# 📋 Changes — Morse Kids Lab

All notable changes to this project are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/).

---

## [Unreleased] — 2026-12-10 {#unreleased}

### Added {#unreleased-added}
- **Full French and Arabic translation** of the app: every tab, help window, glossary, challenge hints, messages, activity log and input hints
- **Language flags** (UK / France / Algeria) replace the language dropdown; the choice is remembered
- **Language links** — `index.html?lang=fr` or `?lang=ar` opens the app directly in that language
- **Documentation in 3 languages** — README, HOWTO and CHANGES in English, French (`-fr`) and Arabic (`-ar`), built with `make_docs.py`

---

## [v1.2] — 2025-02-22

### Fixed
- **Help modal i18n** — All help modal text (Quick Start steps, controls, Morse basics, keyboard shortcuts, about) now fully translates to all 3 languages (EN/FR/AR)
- **HTML keys with markup** — `setLanguage()` now uses `innerHTML` for keys containing `<strong>` tags (qs1–qs6)
- **File naming** — Renamed `CHANGELOG` → `CHANGES` (as per project convention)
- **Doc links** — Help modal footer links now point to correct `CHANGES.html`

### Added
- **30+ i18n keys** added to all 3 language dictionaries for the Help modal:
  - Quick Start steps (qs1–qs6) in AR/EN/FR
  - Controls labels (hLang, hTheme, hLevel, hBle) with descriptions
  - Morse Basics (ditDesc, dahDesc, sosDesc, oDesc, sosFullDesc)
  - Keyboard shortcuts (kTabs, kConnect, kClose)
  - Section headers (quickStart, controls, morseBasics, keyboard, about)
  - About text (aboutText) in all 3 languages

### Changed
- Version bumped from v1.1 → v1.2
- `CHANGELOG.md/.html` renamed to `CHANGES.md/.html`
- About text updated to v1.2 in all languages

---

## [v1.1] — 2025-02-22

### Added
- **Floating Help Button (FAB)** — persistent `?` button in bottom-left corner with pulse animation
- **Help Modal** — full overlay modal with quick start guide, controls reference, Morse basics, keyboard shortcuts, and about section
- **Keyboard Shortcuts** — `1`–`8` switch tabs, `Space` toggle BLE, `H` or `?` open help, `Esc` close modals
- **Documentation package:**
  - `README.md` + `README.html` — project overview, features, quick start, compatibility
  - `HOWTO.md` + `HOWTO.html` — detailed installation, usage, micro:bit setup, troubleshooting
  - `CHANGELOG.md` + `CHANGELOG.html` — version history (this file)
- **Links to documentation** from within the Help modal
- **Version display** updated to v1.1 in log footer and about section

### Changed
- Version bumped from v1.0 → v1.1
- Responsive layout updated for help modal on mobile
- ZIP package naming convention: `morse-kids-lab-v{VERSION}.zip`

### Fixed
- Help tab content now also accessible via floating button (redundant access paths for better UX)

---

## [v1.0] — 2025-02-22

### Added — Initial Release

#### Core Modules
- **📚 Learn Tab** — Interactive Morse code reference chart (A–Z, 0–9), click-to-hear audio playback
- **✏️ Encode Tab** — Text → Morse encoder with real-time conversion, visual lamp flasher, audio playback, speed control (WPM), copy and BLE send
- **🔍 Decode Tab** — Morse → Text decoder with live conversion, audio playback, hint for input format
- **👆 Tap Lab** — Interactive tap button (short=dot, long=dash), auto letter/word detection, waveform visualization, decoded text output
- **🔊 Listen Station** — Audio playback with adjustable frequency (400–1000 Hz) and speed (5–30 WPM), visual timeline with dot/dash indicators
- **🤖 micro:bit Lab** — Real BLE connection via Web Bluetooth API, SVG micro:bit simulator with 5×5 LED matrix, send/receive Morse via Nordic UART Service, MicroPython firmware code with copy button
- **🏆 Challenge Zone** — 4 game modes (Letter Quiz, Word Decode, Speed Round, SOS Challenge), scoring system with streak counter, local high score persistence
- **❓ Help Tab** — Morse glossary, learning path (6 steps), security & ethics section, troubleshooting guide

#### Platform Features
- **Trilingual UI** — English, Français, العربية with full RTL support
- **6 Themes** — Mosque Gold, Zellige Blue, Andalus Green, Space Explorer, Jungle Quest, Robot Lab
- **3 Skill Levels** — 🟢 Newb (analogies), 🔵 Explorer (technical), 🟣 Developer (architecture)
- **Bismillah header** — discreet, centered, calligraphy-inspired with ornaments
- **Activity Log** — timestamped event log with clear/copy functionality
- **Toast Notifications** — success/error/info toasts
- **Status Pill** — BLE connection status indicator in header
- **Web Audio API** — OscillatorNode-based Morse beep synthesis
- **BLE Architecture** — Nordic UART Service (NUS), chunked TX (20-byte MTU), RX notifications, auto-reconnect (3 attempts)
- **CSS Theme System** — 6 themes via CSS custom properties on `[data-theme]`
- **Privacy-first** — no server, no tracking, no cookies, all local
- **Responsive design** — mobile-friendly layout

#### micro:bit Integration
- Web Bluetooth pairing with `BBC micro:bit` name prefix filter
- UART Service UUID: `6e400001-b5a3-f393-e0a9-e50e24dcca9e`
- TX characteristic (notify): `6e400003-...`
- RX characteristic (write): `6e400002-...`
- Two-way communication: app sends text Morse, micro:bit sends button taps back
- SVG simulator with clickable A/B buttons and LED matrix
- MicroPython firmware provided in-app with copy button

---

## Version Naming Convention

**Package format:** `morse-kids-lab-v{MAJOR}.{MINOR}.zip`

- **MAJOR** — Breaking changes or complete rewrites
- **MINOR** — New features, improvements, or fixes
