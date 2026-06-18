# 🎯 PSA Auto-Sniper & Clipboard Checker

Ein blitzschnelles Python-Tool für Pokémon- und TCG-Sammler, um PSA-Zertifikatsnummern aus Live-Streams (z. B. Whatnot, Twitch, YouTube) oder Bildern auszulesen und in Echtzeit zu überprüfen. 

Anstatt die 8-stellige Nummer mühsam abzutippen, während die Auktion läuft, nutzt dieses Tool OCR (Texterkennung), um die Nummer auf Knopfdruck vom Bildschirm zu snipen und die offizielle PSA-Datenbank in deinem Standardbrowser zu öffnen.

## ✨ Features
* **Full-Screen Auto-Scan:** Fotografiert alle angeschlossenen Monitore gleichzeitig.
* **Smart Taskbar-Crop:** Schneidet die Windows-Taskleiste automatisch ab, damit Datumsanzeigen (z.B. 18.06.2026) nicht fälschlicherweise als PSA-Nummer erkannt werden.
* **Zwischenablagen-Support:** Du kannst Bilder mit dem Snipping Tool ausschneiden oder Bilddateien im Explorer kopieren (`STRG + C`) und direkt scannen.
* **AI Upscaling & Filter:** Erhöht Kontrast und Auflösung im Hintergrund für unscharfe Webcams in Streams.
* **Hotkey Control:** Volle Bedienung über Tastaturkürzel (`Leertaste` / `STRG + V`), ohne die Maus bewegen zu müssen.

## 🛠️ Voraussetzungen
1. **Python 3.x** muss installiert sein.
2. **Tesseract OCR** muss auf dem Windows-PC installiert sein (Standardpfad: `C:\Program Files\Tesseract-OCR\tesseract.exe`). [Download hier](https://github.com/UB-Mannheim/tesseract/wiki).

## 🚀 Installation

1. Klone dieses Repository oder lade die `.py`-Datei herunter.
2. Öffne dein Terminal und installiere die benötigten Python-Bibliotheken:
```bash
pip install mss pytesseract pillow
