import os
import time
import threading
import tkinter as tk
import pyautogui
import numpy as np
import easyocr

# Nombre del archivo para persistencia de datos
ARCHIVO_DATOS = "contador_muertes.txt"

class DeathCounter:
    def __init__(self):
        self.deaths = self.cargar_muertes()
        self.running = True
        
        print(">>> Cargando EasyOCR...")
        self.reader = easyocr.Reader(['es']) 
        
        self.root = tk.Tk()
        self.root.title("Terraria Counter Pro")
        
        # --- CONFIGURACIÓN DE OVERLAY ---
        self.root.attributes("-topmost", True)      # Siempre al frente
        self.root.overrideredirect(True)           # Quita bordes
        self.root.attributes("-transparentcolor", "#1a1a1a") # Fondo invisible
        
        # Posición inicial (puedes cambiarla aquí)
        self.root.geometry("+100+100") 
        self.root.configure(bg='#1a1a1a') 
        
        # --- LÓGICA PARA MOVER EL CONTADOR ---
        # Al hacer clic y arrastrar, llamamos a estas funciones
        self.root.bind("<Button-1>", self.iniciar_movimiento)
        self.root.bind("<B1-Motion>", self.realizar_movimiento)

        self.label = tk.Label(self.root, text=f"MUERTES: {self.deaths}", 
                              font=("Consolas", 28, "bold"), fg="#ff4444", bg="#1a1a1a")
        self.label.pack(expand=True)
        
        self.mantener_frente()

    # Funciones técnicas para calcular el desplazamientodel mouse
    def iniciar_movimiento(self, event):
        self.x = event.x
        self.y = event.y

    def realizar_movimiento(self, event):
        deltax = event.x - self.x
        deltay = event.y - self.y
        x = self.root.winfo_x() + deltax
        y = self.root.winfo_y() + deltay
        self.root.geometry(f"+{x}+{y}")

    def mantener_frente(self):
        self.root.lift()
        self.root.attributes("-topmost", True)
        self.root.after(2000, self.mantener_frente)

    def cargar_muertes(self):
        """Carga el progreso guardado"""
        if os.path.exists(ARCHIVO_DATOS):
            try:
                with open(ARCHIVO_DATOS, "r") as f:
                    return int(f.read().strip())
            except: return 0
        return 0

    def guardar_muertes(self):
        """Guarda cada muerte detectada"""
        try:
            with open(ARCHIVO_DATOS, "w") as f:
                f.write(str(self.deaths))
        except: pass

    def monitor_screen(self):
        """Detección por imagen (OCR)"""
        COOLDOWN_MUERTE = 30 # Evita el doble conteo
        last_death_time = 0 

        while self.running:
            try:
                ancho, alto = pyautogui.size()
                region = (ancho//4, alto//3, ancho//2, alto//3) 
                screenshot = pyautogui.screenshot(region=region)
                frame = np.array(screenshot)
                
                results = self.reader.readtext(frame, detail=0)
                text_detected = " ".join(results).lower()

                # Palabras clave del proyecto
                keywords = ["matado", "aniquilado", "murió", "falleció", "mordió", "polvo", "eliminado"]

                if any(key in text_detected for key in keywords):
                    tiempo_actual = time.time()
                    if tiempo_actual - last_death_time > COOLDOWN_MUERTE:
                        self.deaths += 1
                        self.label.config(text=f"MUERTES: {self.deaths}")
                        self.guardar_muertes()
                        last_death_time = tiempo_actual 
                        print(f"💀 Muerte única detectada. Total: {self.deaths}")
            except: pass
            time.sleep(1) 

    def start(self):
        thread = threading.Thread(target=self.monitor_screen, daemon=True)
        thread.start()
        self.root.mainloop()
        self.running = False

if __name__ == "__main__":
    app = DeathCounter()
    app.start()