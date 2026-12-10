# 📘 Guide pratique — Labo Morse Enfants v1.2

> **بِسْمِ ٱللَّٰهِ ٱلرَّحْمَـٰنِ ٱلرَّحِيمِ**

Un guide complet, pas à pas, pour installer et utiliser le Labo Morse Enfants, et en profiter au maximum.

---

## Sommaire {#table-of-contents}

1. [Ce qu'il faut](#1-requirements)
2. [Installation](#2-installation)
3. [Premier lancement](#3-first-launch)
4. [Visite de l'appli — les 8 onglets](#4-app-tour--all-8-tabs)
5. [Connecter un micro:bit en BLE](#5-microbit-ble-setup)
6. [Raccourcis clavier](#6-keyboard-shortcuts)
7. [Thèmes et langues](#7-themes--languages)
8. [Niveaux](#8-skill-levels)
9. [Le bouton d'aide flottant](#9-the-floating-help-button)
10. [Dépannage](#10-troubleshooting)
11. [Pour les parents et les enseignants](#11-for-parents--teachers)
12. [Questions fréquentes](#12-faq)

---

## 1. Ce qu'il faut {#1-requirements}

### Le minimum (appli seule) {#minimum-requirements-app-only}

| Quoi | Il faut |
|------|-------------|
| **Navigateur** | N'importe quel navigateur récent (Chrome, Firefox, Safari, Edge) |
| **Système** | Windows 10+, macOS 10.14+, Linux, Android 8+, iOS 14+ |
| **Écran** | 320 px de large au minimum (fonctionne sur téléphone) |
| **Son** | Haut-parleur ou casque (pour les bips Morse) |
| **Internet** | Seulement au premier chargement, pour les polices Google ; ensuite tout marche hors ligne |

### Pour connecter un micro:bit en BLE {#for-ble-microbit-connection}

| Quoi | Il faut |
|------|-------------|
| **Navigateur** | Chrome 56+ ou Edge 79+ (Web Bluetooth obligatoire) |
| **Bluetooth** | Bluetooth 4.0+ (BLE) sur ton ordinateur ou ton téléphone |
| **micro:bit** | BBC micro:bit V1.5 ou V2 (V2 conseillé, il a un haut-parleur) |
| **Câble USB** | micro-USB (V1) ou USB-C (V2) pour envoyer le programme |
| **Programme** | Programme Morse en MicroPython (fourni dans l'appli) |

---

## 2. Installation {#2-installation}

### Méthode A : ouvrir directement (le plus facile) {#method-a-direct-open-easiest}

1. **Décompresse** l'archive `morse-kids-lab-v1.2.zip`
2. **Ouvre** `index.html` en double-cliquant dessus dans ton explorateur de fichiers
3. C'est tout ! L'appli tourne entièrement dans ton navigateur

> ⚠️ Le BLE ne marche PAS quand la page est ouverte en `file://` dans la plupart des navigateurs. Utilise la méthode B pour le BLE.

### Méthode B : serveur local (obligatoire pour le BLE) {#method-b-local-server-required-for-ble}

Le Web Bluetooth a besoin d'un contexte sécurisé (HTTPS ou localhost).

#### Option 1 : Python (déjà installé sur Mac et Linux) {#option-1-python-pre-installed-on-maclinux}

```bash
# Va dans le dossier de l'appli
cd morse-kids-lab-v1.2

# Lance le serveur
python3 -m http.server 8000

# Ouvre dans le navigateur
# → http://localhost:8000
```

#### Option 2 : Node.js {#option-2-nodejs}

```bash
# Installe serve pour tout le système (une seule fois)
npm install -g serve

# Va dans le dossier et lance
cd morse-kids-lab-v1.2
serve .

# Ouvre dans le navigateur
# → http://localhost:3000
```

#### Option 3 : PHP {#option-3-php}

```bash
cd morse-kids-lab-v1.2
php -S localhost:8000

# → http://localhost:8000
```

#### Option 4 : extension Live Server de VS Code {#option-4-vs-code-live-server-extension}

1. Installe l'extension **Live Server** dans VS Code
2. Ouvre le dossier `morse-kids-lab-v1.2` dans VS Code
3. Clic droit sur `index.html` → **Open with Live Server**
4. Le navigateur s'ouvre tout seul sur `http://127.0.0.1:5500`

### Méthode C : mettre en ligne {#method-c-host-online}

Envoie tous les fichiers sur n'importe quel hébergement web (GitHub Pages, Netlify, Vercel, etc.) :

```bash
# Exemple avec GitHub Pages
git init
git add .
git commit -m "Morse Kids Lab v1.2"
git remote add origin https://github.com/TON_NOM/morse-kids-lab.git
git push -u origin main
# Active Pages dans les réglages du dépôt → Source : branche main
```

---

## 3. Premier lancement {#3-first-launch}

À la première ouverture, tu verras :

1. **Le Bismillah en en-tête** — une élégante calligraphie arabe centrée en haut
2. **Le titre** — « Labo Morse Enfants » avec un dégradé animé
3. **Les commandes de l'en-tête** — drapeaux de langue (EN / FR / AR), thème (6 choix), niveau (Débutant / Explorateur / Développeur)
4. **La pastille d'état** — « Déconnecté » (point rouge) : elle indique l'état du BLE
5. **La barre d'onglets** — 8 onglets pour toutes les fonctions
6. **L'onglet Apprendre** — ouvert au départ, avec le tableau du Morse
7. **Le bouton ? flottant** — en bas à gauche, toujours visible

**À essayer en premier :** clique sur une lettre du tableau pour l'entendre en Morse !

---

## 4. Visite de l'appli — les 8 onglets {#4-app-tour--all-8-tabs}

### 📚 Onglet 1 : Apprendre {#tab-1-learn}

**Quoi :** un tableau interactif du code Morse.

**Comment faire :**
1. Parcours les 36 caractères (A–Z, 0–9)
2. **Clique sur un caractère** pour entendre son code Morse en bips
3. Lis l'explication de ton niveau (Débutant / Explorateur / Développeur)
4. Chaque case montre la lettre et son motif de points et de tirets

**Essaie :** clique sur `S` (···) puis `O` (———) puis `S` (···) — tu viens d'entendre SOS !

### ✏️ Onglet 2 : Encoder {#tab-2-encode}

**Quoi :** tape un texte → vois-le et entends-le en Morse.

**Comment faire :**
1. Tape un texte dans la zone de saisie (par exemple « BONJOUR »)
2. Regarde le Morse se mettre à jour en direct en dessous
3. Clique sur **▶ Jouer** pour l'entendre en bips
4. Regarde la **lampe** clignoter à chaque point et chaque tiret
5. Règle la **vitesse (mots/min)** avec le curseur
6. Clique sur **📋 Copier** pour copier le Morse
7. Clique sur **📡 Envoyer au micro:bit** si le BLE est connecté

### 🔍 Onglet 3 : Décoder {#tab-3-decode}

**Quoi :** colle du code Morse → lis le texte décodé.

**Comment faire :**
1. Tape ou colle du Morse avec :
   - `.` ou `·` pour un point (dit)
   - `-` ou `—` pour un tiret (dah)
   - un espace entre les lettres
   - `/` entre les mots
2. Exemple : `.... . .-.. .-.. --- / .-- --- .-. .-.. -..`
3. Le texte décodé s'affiche en dessous, en direct
4. Clique sur **🔊 Jouer** pour entendre le Morse

### 👆 Onglet 4 : Labo Tap {#tab-4-tap-lab}

**Quoi :** deviens télégraphiste ! Tape le Morse toi-même.

**Comment faire :**
1. Appuie sur le gros bouton **TAP**
2. **Appui court** (< 200 ms) = point (dit ·)
3. **Appui long** (≥ 200 ms) = tiret (dah —)
4. **Attends 600 ms** entre deux lettres (détecté automatiquement)
5. **Attends 1400 ms** entre deux mots (détecté automatiquement)
6. Regarde la forme du signal se dessiner pendant que tu tapes
7. Ton texte décodé apparaît en dessous

**Défi :** tape SOS — trois courts, trois longs, trois courts !

### 🔊 Onglet 5 : Station d'écoute {#tab-5-listen-station}

**Quoi :** tape un message et écoute-le en Morse, avec des réglages.

**Comment faire :**
1. Tape ton message dans la zone de saisie
2. Règle la **fréquence** (hauteur du son : 400–1000 Hz, 700 Hz par défaut)
3. Règle la **vitesse** (5–30 mots/min, 15 par défaut)
4. Clique sur **▶ Jouer** pour écouter le message
5. Regarde la **frise** : les points et les tirets s'allument pendant la lecture
6. Clique sur **⏹ Stop** pour arrêter

**Astuce :** 700 Hz est la fréquence CW (onde continue) classique des radioamateurs !

### 🤖 Onglet 6 : Labo micro:bit {#tab-6-microbit-lab}

**Quoi :** connecte un vrai BBC micro:bit en Bluetooth et échangez du Morse.

**Les sections :**

**A. Connexion BLE**
1. Clique sur **📡 Connecter** pour chercher ton micro:bit
2. Choisis ton micro:bit dans la fenêtre du navigateur
3. L'état passe au vert : « Connecté »
4. Le nom de l'appareil et les infos de connexion s'affichent

**B. Simulateur**
- Utilise le micro:bit virtuel à l'écran, même sans carte
- Clique sur le bouton **A** = point · (les LED affichent un petit losange)
- Clique sur le bouton **B** = tiret — (les LED affichent un grand losange)
- Clique sur **🔄 Réinitialiser** pour effacer

**C. Envoyer / recevoir**
- Tape un message → clique sur **📡 Envoyer** pour l'envoyer en Morse au micro:bit
- Le micro:bit bipe et fait clignoter chaque point et chaque tiret
- Appuie sur les boutons A/B du vrai micro:bit → l'appli reçoit et décode

**D. Le programme**
- Déplie la section MicroPython pour voir le programme
- Clique sur **📋 Copier le code** pour le copier
- Envoie-le sur ton micro:bit (voir la section 5 plus bas)

### 🏆 Onglet 7 : Zone Défi {#tab-7-challenge-zone}

**Quoi :** teste tes connaissances en Morse avec 4 modes de jeu !

**Modes de jeu :**

| Mode | Comment ça marche |
|------|-------------|
| 🔤 **Quiz des lettres** | Un motif Morse s'affiche → choisis la bonne lettre parmi 4 |
| 📝 **Décoder un mot** | Décode un mot entier écrit en Morse → tape ta réponse |
| ⚡ **Course de vitesse** | Comme le quiz des lettres, mais avec un chrono de 10 secondes ! |
| 🆘 **Défi SOS** | Tape correctement le motif Morse de SOS (··· ——— ···) |

**Points :**
- Bonne réponse = +10 points (+20 en course de vitesse)
- Le compteur de série compte les bonnes réponses d'affilée
- Le meilleur score est gardé sur l'appareil (même après avoir fermé le navigateur)
- Série de 3 ou plus = message « 🔥 Super série ! »

### ❓ Onglet 8 : Aide {#tab-8-help}

**Quoi :** des fiches et des guides.

**Contient :**
- **Glossaire Morse** — dit, dah, mots/min, Farnsworth, CW, SOS, BLE, UART, NUS, GATT, MTU, codage
- **Parcours d'apprentissage** — 6 étapes, des bases jusqu'à la maîtrise du BLE
- **Sécurité et éthique** — codage ou chiffrement, sécurité du BLE, communiquer avec respect
- **Dépannage** — solutions aux problèmes courants de BLE et de son

---

## 5. Connecter un micro:bit en BLE {#5-microbit-ble-setup}

### Installer le programme sur le micro:bit, pas à pas {#step-by-step-microbit-firmware-installation}

#### Ce qu'il te faut {#what-you-need}
- Un BBC micro:bit (V1.5 ou V2)
- Un câble USB (micro-USB pour la V1, USB-C pour la V2)
- Un ordinateur avec Chrome ou Edge

#### Étape 1 : récupérer le programme {#step-1-get-the-firmware-code}

1. Ouvre le Labo Morse Enfants dans ton navigateur
2. Va dans l'onglet **🤖 micro:bit**
3. Descends jusqu'à **« Programme micro:bit (MicroPython) »**
4. Clique sur la flèche pour afficher le code
5. Clique sur **📋 Copier le code**

#### Étape 2 : envoyer le programme sur la carte {#step-2-flash-the-firmware}

**Option A : python.microbit.org (conseillé)**

1. Va sur [python.microbit.org](https://python.microbit.org)
2. Efface le code déjà présent dans l'éditeur
3. Colle le programme copié
4. Branche ton micro:bit en USB
5. Clique sur **Send to micro:bit**
6. Attends que la LED jaune arrête de clignoter

**Option B : éditeur Mu**

1. Télécharge l'[éditeur Mu](https://codewith.mu)
2. Choisis le mode « BBC micro:bit »
3. Colle le programme
4. Clique sur **Flash**

#### Étape 3 : activer le Bluetooth {#step-3-enable-bluetooth}

Une fois le programme envoyé :
1. Débranche l'USB (le micro:bit marche sur pile ou sur alimentation USB)
2. Le micro:bit annonce maintenant son nom Bluetooth
3. En cherchant les appareils, tu dois voir « BBC micro:bit [xxxxx] »

#### Étape 4 : se connecter depuis l'appli {#step-4-connect-from-the-app}

1. Ouvre le Labo Morse Enfants sur `http://localhost:8000` (ou une adresse HTTPS)
2. Va dans l'onglet **🤖 micro:bit**
3. Clique sur **📡 Connecter**
4. Une fenêtre du navigateur affiche les appareils disponibles
5. Choisis ton micro:bit (par exemple « BBC micro:bit [zutev] »)
6. Clique sur **Associer** si on te le demande
7. La pastille d'état passe au vert : « Connecté »

#### Étape 5 : teste ! {#step-5-test-it}

- Tape « SOS » dans la zone d'envoi → clique sur **📡 Envoyer**
- Ton micro:bit bipe ··· ——— ··· et fait clignoter ses LED !
- Appuie sur le **bouton A** du micro:bit → l'appli affiche un point
- Appuie sur le **bouton B** du micro:bit → l'appli affiche un tiret

### Câblage (buzzer externe, facultatif) {#wiring-optional-external-buzzer}

Pour le micro:bit V1 (pas de haut-parleur intégré) :

```
micro:bit broche 0 ──── Buzzer + (positif)
micro:bit GND      ──── Buzzer − (négatif)
```

Le micro:bit V2 a un haut-parleur intégré : aucun câblage nécessaire !

---

## 6. Raccourcis clavier {#6-keyboard-shortcuts}

| Touche | Action |
|-----|--------|
| `1` – `8` | Changer d'onglet |
| `Espace` | Connecter / déconnecter le BLE |
| `H` ou `?` | Ouvrir / fermer la fenêtre d'aide |
| `Échap` | Fermer la fenêtre d'aide |

> Les raccourcis sont désactivés pendant que tu tapes dans une zone de saisie.

---

## 7. Thèmes et langues {#7-themes--languages}

### Changer de thème {#changing-theme}

Utilise le menu **Thème** en haut à droite :

| Thème | Couleurs | Police |
|-------|-------------|-----------|
| 🕌 Mosque Gold | Bleu nuit + or | Righteous |
| 🔷 Zellige Blue | Bleu marine + cyan | Righteous |
| 🌿 Andalus Green | Vert forêt + émeraude | Righteous |
| 🚀 Space | Violet + cyan | Orbitron |
| 🌴 Jungle | Vert foncé + vert citron | Bangers |
| 🤖 Robot | Bleu nuit + bleu | Orbitron |

### Changer de langue {#changing-language}

Clique sur un **drapeau** en haut à droite :

- **Drapeau britannique** — English (de gauche à droite)
- **Drapeau français** — Français (de gauche à droite)
- **Drapeau algérien** — العربية, arabe (de droite à gauche : toute la page se retourne automatiquement)

L'appli retient ton choix. Pour partager un lien qui s'ouvre dans une langue précise, ajoute `?lang=` à l'adresse :
`index.html?lang=en`, `index.html?lang=fr` ou `index.html?lang=ar`.

---

## 8. Niveaux {#8-skill-levels}

Utilise le menu **Niveau** pour choisir la profondeur des explications :

| Niveau | Pour qui | Style |
|-------|---------|-------|
| 🟢 **Débutant** | 8–10 ans, premiers pas | Comparaisons amusantes, mots simples |
| 🔵 **Explorateur** | 11–13 ans, curieux | Vocabulaire technique, notions |
| 🟣 **Développeur** | 14 ans et plus, futurs codeurs | Architecture, protocoles, code |

Chaque onglet affiche une explication différente selon le niveau choisi.

---

## 9. Le bouton d'aide flottant {#9-the-floating-help-button}

Le bouton **?** en bas à gauche est toujours visible :

- **Clique dessus** → la fenêtre d'aide s'ouvre par-dessus l'appli
- **La fenêtre d'aide contient :**
  - 🚀 Démarrage rapide (6 étapes)
  - 🎛️ Les commandes
  - 📡 Les bases du Morse (dit, dah, SOS)
  - ⌨️ Les raccourcis clavier
  - ℹ️ À propos + liens vers la documentation
- **Pour la fermer** → clique sur ✕, clique à côté, ou appuie sur `Échap`

---

## 10. Dépannage {#10-troubleshooting}

### Le BLE ne se connecte pas {#ble-wont-connect}

| Problème | Solution |
|---------|----------|
| Pas de fenêtre « Connecter » | Utilise Chrome ou Edge (Firefox et Safari ne gèrent pas le Web Bluetooth) |
| Le micro:bit n'apparaît pas | Vérifie que le micro:bit est allumé et pas connecté à un autre appareil |
| « Caractéristiques UART introuvables » | Renvoie le programme MicroPython : le service UART n'est peut-être pas activé |
| La connexion coupe | Reste à moins de ~10 m ; évite les autres appareils BLE autour |
| « Web Bluetooth indisponible » | Vérifie que tu es sur `localhost` ou en HTTPS (pas en `file://`) |

### Pas de son {#audio-not-playing}

| Problème | Solution |
|---------|----------|
| Pas de son au premier clic | Clique d'abord n'importe où sur la page : les navigateurs exigent une action de l'utilisateur pour le son |
| Très faible | Vérifie le volume de l'appareil ; essaie de changer la fréquence dans l'onglet Écouter |
| Son déformé | Baisse la fréquence ou la vitesse |

### Problèmes d'affichage {#app-issues}

| Problème | Solution |
|---------|----------|
| Page mal affichée | Essaie un autre navigateur ou vide le cache |
| L'arabe ne s'affiche pas de droite à gauche | Vérifie que tu as cliqué sur le drapeau algérien (arabe) |
| Scores perdus | Les scores sont gardés dans le localStorage : effacer les données du navigateur les remet à zéro |
| Les polices ne se chargent pas | Il faut Internet au premier chargement pour les polices Google |

---

## 11. Pour les parents et les enseignants {#11-for-parents--teachers}

### Intérêt pédagogique {#educational-value}

Le Labo Morse Enfants enseigne :

- **Les bases du codage** — comment une information peut prendre différentes formes
- **Le binaire** — le Morse n'utilise que 2 symboles, comme les ordinateurs utilisent 0 et 1
- **Le rythme et la précision** — bien communiquer demande de la précision
- **Les bases de l'IoT** — une vraie communication sans fil avec le micro:bit
- **La sécurité** — codage ou chiffrement, sécurité physique, consentement
- **La résolution de problèmes** — défis de décodage et reconnaissance de motifs

### En classe {#classroom-use}

- Fonctionne sur les Chromebooks de l'école (Chrome gère le Web Bluetooth)
- Rien à installer : il suffit de servir l'appli depuis l'ordinateur de l'enseignant ou le réseau de l'école
- Pas besoin d'Internet après le premier chargement
- Pas de comptes, pas de collecte de données, pas de pistage
- Les élèves peuvent travailler seuls ou à deux (l'un envoie, l'autre reçoit en BLE)
- La Zone Défi sert d'évaluation intégrée
- Les 3 niveaux permettent de différencier dans une même activité

### Sécurité {#safety}

- **Aucun accès réseau** — tout est en local
- **Aucune donnée personnelle gardée** — seulement les scores des défis dans le localStorage
- **Le BLE demande l'accord** — le navigateur demande toujours la permission
- **Contenu adapté à l'âge** — humour propre, ton respectueux
- **Adapté aux valeurs islamiques** — respect des valeurs culturelles

---

## 12. Questions fréquentes {#12-faq}

**Q : Faut-il un micro:bit pour utiliser l'appli ?**
R : Non ! L'appli marche entièrement sans carte. Le simulateur offre un micro:bit virtuel. La connexion BLE est facultative.

**Q : Est-ce que ça marche hors ligne ?**
R : Oui, après le premier chargement (qui récupère les polices Google). Toute la logique est locale.

**Q : Deux micro:bit peuvent-ils communiquer entre eux ?**
R : Le programme actuel gère la communication appli ↔ micro:bit. Pour micro:bit ↔ micro:bit, il faudrait le module radio (fonction prévue plus tard).

**Q : Mes données sont-elles en sécurité ?**
R : Oui, totalement. Aucune donnée ne quitte ton appareil. Pas de serveur, pas de statistiques, pas de cookies.

**Q : Puis-je modifier l'appli ?**
R : Oui ! C'est du HTML/CSS/JS pur : n'importe quel éditeur de texte suffit.

**Q : Pour quel âge ?**
R : De 8 à 15 ans, mais les 3 niveaux la rendent accessible aux plus jeunes et intéressante pour les plus grands.

**Q : Pourquoi le BLE demande-t-il Chrome ?**
R : La Web Bluetooth API n'est aujourd'hui gérée que par les navigateurs basés sur Chromium (Chrome, Edge, Opera).

---

*Labo Morse Enfants v1.2 — Workshop DIY · Fait avec ❤️ pour les jeunes apprenants*
