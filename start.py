import os
import sys

# Fix per PyInstaller con flag --noconsole e multiprocessing in Windows
if sys.stdout is None:
    sys.stdout = open(os.devnull, 'w')
if sys.stderr is None:
    sys.stderr = open(os.devnull, 'w')

import multiprocessing
import pystray
from PIL import Image, ImageDraw
import winreg
import ctypes
import ctypes.wintypes
from px import main

def avvia_px():
    # Sovrascriviamo gli argomenti di sistema per "fissare" le opzioni
    sys.argv = [
        "px.exe",
        "--server=proxy01.castelli.local:3128",
        "--port=8888",
        "--workers=1"
    ]
    
    # Avvia la logica principale di px
    main.main()

def create_image():
    # Generate a 64x64 transparent image
    image = Image.new('RGBA', (64, 64), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    # Draw a green circle (status: running)
    draw.ellipse((8, 8, 56, 56), fill='green')
    return image

def set_proxy_env(value):
    try:
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Environment", 0, winreg.KEY_ALL_ACCESS)
        for name in ["HTTP_PROXY", "HTTPS_PROXY"]:
            if value:
                winreg.SetValueEx(key, name, 0, winreg.REG_SZ, value)
            else:
                try:
                    winreg.DeleteValue(key, name)
                except FileNotFoundError:
                    pass
        winreg.CloseKey(key)
        
        HWND_BROADCAST = 0xFFFF
        WM_SETTINGCHANGE = 0x001A
        SMTO_ABORTIFHUNG = 0x0002
        result = ctypes.wintypes.DWORD()
        ctypes.windll.user32.SendMessageTimeoutW(
            HWND_BROADCAST, WM_SETTINGCHANGE, 0, "Environment", SMTO_ABORTIFHUNG, 1000, ctypes.byref(result)
        )
    except Exception as e:
        print(f"Failed to set proxy env: {e}")

if __name__ == '__main__':
    # Necessario per PyInstaller in ambiente Windows
    multiprocessing.freeze_support()
    
    # Prevenzione di avvii multipli tramite Windows Mutex
    # Il nome del Mutex deve essere unico per questa applicazione
    mutex_name = "Global\\PxProxyTrayAppMutex"
    ERROR_ALREADY_EXISTS = 183
    
    # Crea il Mutex
    mutex = ctypes.windll.kernel32.CreateMutexW(None, False, mutex_name)
    last_error = ctypes.windll.kernel32.GetLastError()
    
    if last_error == ERROR_ALREADY_EXISTS:
        # L'applicazione è già in esecuzione
        print("L'applicazione è già in esecuzione.")
        sys.exit(0)

    # Avvia px in un processo in background
    px_process = multiprocessing.Process(target=avvia_px, daemon=True)
    px_process.start()

    # Imposta le variabili d'ambiente proxy
    set_proxy_env("http://localhost:8888")

    # Azione eseguita al click su "Esci"
    def on_quit(icon, item):
        set_proxy_env(None) # Rimuovi le variabili
        px_process.terminate()
        px_process.join()  # Attendi la fine del processo pulita
        icon.stop()        # Chiudi la tray icon

    # Crea l'icona e il menu
    menu = pystray.Menu(pystray.MenuItem('Esci', on_quit))
    icon = pystray.Icon("px-proxy", create_image(), "Px Proxy", menu)
    
    # Avvia il loop dell'app tray
    icon.run()
    
    # Rilascia e chiudi l'handle del Mutex alla chiusura
    if mutex:
        ctypes.windll.kernel32.ReleaseMutex(mutex)
        ctypes.windll.kernel32.CloseHandle(mutex)
