import tkinter as tk
import mss
import pytesseract
from PIL import Image, ImageEnhance, ImageOps, ImageGrab
import webbrowser
import re
import ctypes

# Windows DPI Fix
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
except Exception:
    pass

TESSERACT_PATH = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH

class PSAUltimateSniper:
    def __init__(self, root):
        self.root = root
        self.root.title('PSA Auto-Sniper & Clipboard')
        self.root.attributes('-topmost', True)
        
        # Etwas höher gemacht, damit beide Buttons Platz haben
        self.root.geometry('350x200')

        self.frame = tk.Frame(root, bg='#121212', bd=3)
        self.frame.pack(fill='both', expand=True)

        self.label = tk.Label(
            self.frame, 
            text="[LEERTASTE] = Stream Scannen\n[STRG + V] = Zwischenablage Scannen", 
            fg="#FFFFFF", 
            bg="#121212",
            font=("Arial", 10, "bold")
        )
        self.label.pack(pady=15)

        # Button für Stream-Scan
        self.btn_screen = tk.Button(
            self.frame, 
            text="STREAM SCANNEN [ LEERTASTE ]", 
            command=self.scan_screen, 
            bg="#00FF66", 
            fg="#000000",
            font=("Arial", 9, "bold"),
            activebackground="#00CC52",
            cursor="hand2"
        )
        self.btn_screen.pack(side="bottom", fill="x", padx=20, pady=5)

        # Button für Zwischenablagen-Scan
        self.btn_clip = tk.Button(
            self.frame, 
            text="ZWISCHENABLAGE SCANNEN [ STRG+V ]", 
            command=self.scan_clipboard, 
            bg="#00BFFF", # Cooles Blau zur Unterscheidung
            fg="#000000",
            font=("Arial", 9, "bold"),
            activebackground="#0099CC",
            cursor="hand2"
        )
        self.btn_clip.pack(side="bottom", fill="x", padx=20, pady=5)

        # Hotkeys binden
        self.root.bind('<space>', lambda event: self.scan_screen())
        self.root.bind('<Return>', lambda event: self.scan_screen())
        # STRG+V Hotkey (Achtung: kleines 'v' bei tkinter)
        self.root.bind('<Control-v>', lambda event: self.scan_clipboard())

    def process_image(self, img, text_mode):
        # Gemeinsame Bildoptimierung und Analyse-Logik
        img = img.resize((img.width * 2, img.height * 2), Image.Resampling.LANCZOS)
        img = ImageOps.grayscale(img)
        img = ImageEnhance.Contrast(img).enhance(2.0)
        
        raw_text = pytesseract.image_to_string(img, config=f'--psm {text_mode}')
        numbers = re.findall(r'\b\d{7,9}\b', raw_text)

        if numbers:
            cert_num = numbers[0]
            self.label.config(text=f"Gefunden: {cert_num}\nÖffne PSA Website...", fg="#00FF66")
            webbrowser.open(f'https://www.psacard.com/cert/{cert_num}')
        else:
            self.label.config(text="Keine gültige PSA-Nummer im Bild gefunden!", fg="#FF3333")

    def scan_screen(self):
        self.label.config(text="Scanne alle Monitore...", fg="#FFFF00")
        self.root.update()
        try:
            with mss.mss() as sct:
                monitor = sct.monitors[0]
                sct_img = sct.grab(monitor)
                img = Image.frombytes("RGB", sct_img.size, sct_img.bgra, "raw", "BGRX")
                
                # Taskleiste abschneiden (wie gehabt)
                img = img.crop((0, 0, img.width, img.height - 100))
                self.process_image(img, 11)
        except Exception as e:
            self.label.config(text=f"Fehler: {str(e)}", fg="#FF3333")

    def scan_clipboard(self):
        self.label.config(text="Prüfe Zwischenablage...", fg="#FFFF00")
        self.root.update()
        try:
            # Greift den Inhalt der Windows-Zwischenablage ab
            clipboard_content = ImageGrab.grabclipboard()
            
            if clipboard_content is None:
                self.label.config(text="Zwischenablage ist leer oder kein Bild!", fg="#FF3333")
                return
            
            # Fall 1: Eine Datei wurde im Explorer kopiert (Windows gibt eine Liste von Pfaden zurück)
            if isinstance(clipboard_content, list):
                # Wir nehmen einfach die erste kopierte Datei
                img = Image.open(clipboard_content[0])
            # Fall 2: Ein reines Bild wurde kopiert (z.B. via Snipping Tool oder "Bild kopieren")
            else:
                img = clipboard_content
            
            # Bei isolierten Bildern funktioniert PSM 3 oft besser als PSM 11
            self.process_image(img, 3)

        except Exception as e:
            self.label.config(text=f"Fehler beim Lesen des Bildes:\n{str(e)}", fg="#FF3333")

if __name__ == "__main__":
    root = tk.Tk()
    app = PSAUltimateSniper(root)
    root.mainloop()
