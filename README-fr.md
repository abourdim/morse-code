# 📡 Labo Morse Enfants — v1.2

> **بِسْمِ ٱللَّٰهِ ٱلرَّحْمَـٰنِ ٱلرَّحِيمِ**

Une appli web ludique et éducative qui apprend le **code Morse** aux enfants (8 à 15 ans), avec une vraie connexion **micro:bit en Bluetooth (BLE)**, des sons générés en direct, des défis interactifs et trois langues.

**Workshop DIY** · Respect de la vie privée · Tout en local · Adapté aux valeurs islamiques

---

## ✨ Fonctionnalités {#fonctionnalites}

| Module | Description |
|--------|-------------|
| 📚 **Apprendre** | Tableau interactif de l'alphabet Morse : clique sur une lettre pour l'entendre |
| ✏️ **Encoder** | Texte → Morse, avec lampe clignotante et son |
| 🔍 **Décoder** | Morse → texte, conversion en direct |
| 👆 **Labo Tap** | Appuie sur le bouton pour envoyer du Morse (court = point, long = tiret), avec la forme du signal |
| 🔊 **Écouter** | Lecture audio avec réglage de la fréquence et de la vitesse, et frise visuelle |
| 🤖 **Labo micro:bit** | Vraie connexion BLE + simulateur SVG avec matrice de 5×5 LED |
| 🏆 **Défi** | 4 modes de jeu : quiz des lettres, décoder un mot, course de vitesse, défi SOS |
| ❓ **Aide** | Glossaire, parcours d'apprentissage, sécurité et éthique, dépannage, bouton d'aide flottant |

### Fonctionnalités de la plateforme {#plateforme}

- 🌍 **Trois langues** — English, Français, العربية (avec affichage de droite à gauche pour l'arabe)
- 🎨 **6 thèmes** — Mosque Gold, Zellige Blue, Andalus Green, Space, Jungle, Robot
- 🎓 **3 niveaux** — 🟢 Débutant · 🔵 Explorateur · 🟣 Développeur
- 📡 **Vrai BLE** — connexion Web Bluetooth au BBC micro:bit (service Nordic UART)
- 🔊 **Web Audio API** — bips Morse générés en temps réel, hauteur et vitesse réglables
- 🔒 **Respect de la vie privée** — pas de serveur, pas de pistage, pas de cookies, 100 % local
- ⌨️ **Raccourcis clavier** — `1`–`8` onglets, `Espace` BLE, `H` aide, `Échap` fermer

---

## 📂 Structure du projet {#structure}

```
morse-kids-lab-v1.2/
├── index.html          ← Point d'entrée de l'appli
├── style.css           ← Thèmes, mise en page, animations
├── script.js           ← Toute la logique : BLE, audio, encodeur, défis
├── favicon.ico         ← Icône de l'appli
├── apple-touch-icon.png← Icône iOS
├── docs.css            ← Style des pages de documentation
├── make_docs.py        ← Génère les pages HTML à partir des fichiers .md
├── README.md           ← Présentation (anglais) ; README-fr.md, README-ar.md
├── HOWTO.md            ← Guide pratique (anglais) ; HOWTO-fr.md, HOWTO-ar.md
├── CHANGES.md          ← Historique des versions (anglais) ; CHANGES-fr.md, CHANGES-ar.md
└── *.html              ← Version HTML de chaque document
```

---

## 🚀 Démarrage rapide {#demarrage-rapide}

### 1. Sans installation (le plus simple) {#sans-installation}

Ouvre simplement `index.html` dans un navigateur récent. C'est tout !

```bash
# Double-clique sur index.html
# OU ouvre-le depuis un terminal :
open index.html        # macOS
xdg-open index.html    # Linux
start index.html       # Windows
```

### 2. Serveur local (conseillé pour le BLE) {#serveur-local}

Le Web Bluetooth demande HTTPS ou localhost :

```bash
# Python
python3 -m http.server 8000

# Node.js
npx serve .

# PHP
php -S localhost:8000
```

Puis va sur : **http://localhost:8000**

### 3. Préparer le micro:bit (facultatif) {#preparer-microbit}

1. Branche ton BBC micro:bit V2 en USB
2. Copie le programme MicroPython depuis l'onglet micro:bit de l'appli
3. Envoie-le sur la carte avec [python.microbit.org](https://python.microbit.org)
4. Ouvre l'appli dans Chrome ou Edge → onglet micro:bit → clique sur **Connecter**

---

## 🌐 Navigateurs compatibles {#navigateurs}

| Navigateur | Web Audio | BLE | Tout fonctionne |
|---------|-----------|-----|-------------|
| Chrome (ordinateur) | ✅ | ✅ | ✅ |
| Chrome (Android) | ✅ | ✅ | ✅ |
| Edge | ✅ | ✅ | ✅ |
| Firefox | ✅ | ❌ | En partie |
| Safari | ✅ | ❌ | En partie |
| Safari (iOS) | ✅ | ❌ | En partie |

> **Le BLE demande Chrome ou Edge.** Tout le reste marche dans n'importe quel navigateur récent.

---

## 🎓 Notions abordées {#notions}

- Encoder et décoder le Morse
- Les systèmes de signaux proches du binaire
- Codage ou chiffrement (une notion de cybersécurité !)
- La communication BLE (Bluetooth basse énergie)
- Le protocole du service Nordic UART
- La communication entre objets connectés
- La synthèse sonore avec la Web Audio API
- Le rythme des signaux (mots par minute, Farnsworth)
- L'histoire du SOS en mer
- Les bons réflexes de sécurité avec les objets connectés

---

## 🔒 Sécurité et éthique {#securite}

- **Le Morse est un codage, PAS un chiffrement** — l'appli enseigne cette différence essentielle en cybersécurité
- **Le BLE a une courte portée (~10 m)** — une introduction à la sécurité physique
- **Accord du navigateur** — le Web Bluetooth demande toujours la permission avant de se connecter
- **Aucune donnée envoyée** — tout reste sur ton appareil
- **Communiquer avec respect** — même en code !

---

## 🕌 Valeurs culturelles {#valeurs}

- Bismillah en en-tête (discret, centré)
- Motifs géométriques islamiques et interface inspirée de la calligraphie
- Ton propre et respectueux, sans humour vulgaire
- Pas de violence, pas de thèmes occultes
- Pensée pour les garçons mais ouverte à tous
- Respect de la vie privée dès la conception

---

## 📖 Documentation {#documentation}

| Document | Description |
|----------|-------------|
| [README-fr.html](README-fr.html) | Ce document en HTML |
| [HOWTO-fr.html](HOWTO-fr.html) | Installation, utilisation et micro:bit pas à pas |
| [CHANGES-fr.html](CHANGES-fr.html) | Historique complet des versions |

---

## 🛠️ Technologies {#technologies}

- **HTML5 + CSS3 + JavaScript pur** — aucune dépendance
- **Web Audio API** — bips générés en temps réel par un oscillateur
- **Web Bluetooth API** — communication BLE GATT directe
- **Variables CSS** — 6 thèmes, changement instantané
- **SVG** — simulateur de carte micro:bit avec matrice de LED interactive
- **LocalStorage** — sert uniquement à garder les scores des défis

---

## 📜 Licence {#licence}

Usage éducatif. Fait partie du projet **Workshop DIY**.

---

## 🤲 Remerciements {#remerciements}

Fait avec ❤️ pour les jeunes apprenants du monde entier.

> *« La recherche du savoir est une obligation pour tout musulman. »* — Le Prophète Muhammad ﷺ
