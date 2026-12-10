# 📋 Nouveautés — Labo Morse Enfants

Tous les changements importants du projet sont notés ici.
Le format suit [Keep a Changelog](https://keepachangelog.com/fr/).

---

## [Non publié] — 2026-12-10 {#unreleased}

### Ajouté {#unreleased-added}
- **Traduction complète en français et en arabe** de l'appli : tous les onglets, la fenêtre d'aide, le glossaire, les consignes des défis, les messages, le journal et les textes d'aide des zones de saisie
- **Drapeaux de langue** (Royaume-Uni / France / Algérie) à la place du menu des langues ; le choix est retenu
- **Liens par langue** — `index.html?lang=fr` ou `?lang=ar` ouvre directement l'appli dans cette langue
- **Documentation en 3 langues** — README, HOWTO et CHANGES en anglais, français (`-fr`) et arabe (`-ar`), générés avec `make_docs.py`

---

## [v1.2] — 2025-02-22 {#v12}

### Corrigé {#v12-corrige}
- **Traduction de la fenêtre d'aide** — tout le texte de la fenêtre d'aide (démarrage rapide, commandes, bases du Morse, raccourcis clavier, à propos) est maintenant traduit dans les 3 langues (EN/FR/AR)
- **Textes avec balises HTML** — `setLanguage()` utilise maintenant `innerHTML` pour les textes qui contiennent des balises `<strong>` (qs1–qs6)
- **Nom des fichiers** — `CHANGELOG` renommé en `CHANGES` (convention du projet)
- **Liens vers la documentation** — les liens en bas de la fenêtre d'aide pointent vers le bon fichier `CHANGES.html`

### Ajouté {#v12-ajoute}
- **Plus de 30 textes traduits** ajoutés aux 3 dictionnaires de langue pour la fenêtre d'aide :
  - Étapes du démarrage rapide (qs1–qs6) en AR/EN/FR
  - Noms des commandes (hLang, hTheme, hLevel, hBle) avec leur description
  - Bases du Morse (ditDesc, dahDesc, sosDesc, oDesc, sosFullDesc)
  - Raccourcis clavier (kTabs, kConnect, kClose)
  - Titres de sections (quickStart, controls, morseBasics, keyboard, about)
  - Texte « À propos » (aboutText) dans les 3 langues

### Modifié {#v12-modifie}
- Version passée de v1.1 → v1.2
- `CHANGELOG.md/.html` renommés en `CHANGES.md/.html`
- Texte « À propos » mis à jour en v1.2 dans toutes les langues

---

## [v1.1] — 2025-02-22 {#v11}

### Ajouté {#v11-ajoute}
- **Bouton d'aide flottant** — bouton `?` toujours visible en bas à gauche, avec une animation de pulsation
- **Fenêtre d'aide** — fenêtre par-dessus l'appli avec démarrage rapide, liste des commandes, bases du Morse, raccourcis clavier et section « À propos »
- **Raccourcis clavier** — `1`–`8` changer d'onglet, `Espace` connecter/déconnecter le BLE, `H` ou `?` ouvrir l'aide, `Échap` fermer les fenêtres
- **Documentation :**
  - `README.md` + `README.html` — présentation du projet, fonctionnalités, démarrage rapide, compatibilité
  - `HOWTO.md` + `HOWTO.html` — installation détaillée, utilisation, micro:bit, dépannage
  - `CHANGELOG.md` + `CHANGELOG.html` — historique des versions (ce fichier)
- **Liens vers la documentation** depuis la fenêtre d'aide
- **Numéro de version** passé à v1.1 en bas du journal et dans « À propos »

### Modifié {#v11-modifie}
- Version passée de v1.0 → v1.1
- Mise en page de la fenêtre d'aide adaptée au téléphone
- Nom des archives ZIP : `morse-kids-lab-v{VERSION}.zip`

### Corrigé {#v11-corrige}
- Le contenu de l'onglet Aide est aussi accessible par le bouton flottant (deux chemins pour plus de confort)

---

## [v1.0] — 2025-02-22 {#v10}

### Ajouté — première version {#v10-ajoute}

#### Modules principaux {#v10-modules}
- **📚 Onglet Apprendre** — tableau interactif du code Morse (A–Z, 0–9), clic pour écouter
- **✏️ Onglet Encoder** — texte → Morse en temps réel, lampe clignotante, son, réglage de la vitesse (mots/min), copie et envoi BLE
- **🔍 Onglet Décoder** — Morse → texte en direct, son, aide sur le format à saisir
- **👆 Labo Tap** — bouton à taper (court = point, long = tiret), détection automatique des lettres et des mots, forme du signal, texte décodé
- **🔊 Station d'écoute** — lecture audio avec fréquence (400–1000 Hz) et vitesse (5–30 mots/min) réglables, frise visuelle des points et tirets
- **🤖 Labo micro:bit** — vraie connexion BLE par la Web Bluetooth API, simulateur SVG du micro:bit avec matrice de 5×5 LED, envoi et réception de Morse par le service Nordic UART, programme MicroPython avec bouton de copie
- **🏆 Zone Défi** — 4 modes de jeu (quiz des lettres, décoder un mot, course de vitesse, défi SOS), points avec compteur de série, meilleur score gardé sur l'appareil
- **❓ Onglet Aide** — glossaire Morse, parcours d'apprentissage (6 étapes), sécurité et éthique, dépannage

#### Fonctionnalités de la plateforme {#v10-plateforme}
- **Interface en trois langues** — English, Français, العربية avec affichage de droite à gauche
- **6 thèmes** — Mosque Gold, Zellige Blue, Andalus Green, Space Explorer, Jungle Quest, Robot Lab
- **3 niveaux** — 🟢 Débutant (comparaisons simples), 🔵 Explorateur (technique), 🟣 Développeur (architecture)
- **Bismillah en en-tête** — discret, centré, inspiré de la calligraphie, avec ornements
- **Journal d'activité** — événements horodatés, avec boutons Effacer et Copier
- **Notifications** — messages de succès, d'erreur et d'information
- **Pastille d'état** — indique la connexion BLE dans l'en-tête
- **Web Audio API** — bips Morse générés par un OscillatorNode
- **Architecture BLE** — service Nordic UART (NUS), envoi découpé en paquets (MTU de 20 octets), réception par notifications, reconnexion automatique (3 essais)
- **Système de thèmes CSS** — 6 thèmes avec des variables CSS sur `[data-theme]`
- **Respect de la vie privée** — pas de serveur, pas de pistage, pas de cookies, tout en local
- **Design adaptatif** — mise en page adaptée au téléphone

#### Intégration micro:bit {#v10-microbit}
- Appairage Web Bluetooth filtré sur le nom `BBC micro:bit`
- UUID du service UART : `6e400001-b5a3-f393-e0a9-e50e24dcca9e`
- Caractéristique TX (notify) : `6e400003-...`
- Caractéristique RX (write) : `6e400002-...`
- Communication dans les deux sens : l'appli envoie le Morse en texte, le micro:bit renvoie les appuis sur ses boutons
- Simulateur SVG avec boutons A/B cliquables et matrice de LED
- Programme MicroPython fourni dans l'appli avec bouton de copie

---

## Numérotation des versions {#numerotation}

**Format des archives :** `morse-kids-lab-v{MAJOR}.{MINOR}.zip`

- **MAJOR** — changements incompatibles ou réécriture complète
- **MINOR** — nouvelles fonctions, améliorations ou corrections
