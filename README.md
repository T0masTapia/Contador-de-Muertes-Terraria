# Terraria Death Counter (OCR Overlay) 💀

Contador de muertes automatizado para **Terraria** desarrollado en Python. Utiliza **Visión Artificial (OCR)** para detectar mensajes de muerte en pantalla y los muestra mediante un overlay transparente que flota sobre el juego.

---

## 🚀 Características principales
* **Visión Artificial**: No lee archivos internos del juego, sino que "ve" la pantalla como un humano usando EasyOCR.
* **Overlay Transparente**: Se sitúa sobre el juego sin bordes y sin interferir con los clics del mouse.
* **Persistencia de Datos**: Guarda automáticamente el progreso en un archivo `.txt`. Si cierras el programa, las muertes se mantienen.
* **Sistema Anti-Duplicado**: Incluye un "cooldown" de 20 segundos para evitar que una misma muerte se cuente dos veces.
* **Interfaz Movible**: Haz clic y arrastra el contador para acomodarlo donde prefieras en tu pantalla.

---

## 🛠️ Requisitos previos
Antes de empezar, asegúrate de tener instalado:
* [Python 3.10+](https://www.python.org/)
* Tener el juego en **Modo Ventana** o **Ventana sin bordes**.

---

## 📦 Instalación y Configuración

Sigue estos pasos en tu terminal para ponerlo en marcha:

### 1. Clonar el proyecto
```bash
git clone [https://github.com/T0masTapia/Contador-de-Muertes-Terraria.git](https://github.com/T0masTapia/Contador-de-Muertes-Terraria.git)
cd Contador-de-Muertes-Terraria

### 🛠️ Instalación
Para usar este contador, abre una terminal en esta carpeta y ejecuta:

# Crear el entorno virtual
python -m venv .venv

# Activar el entorno
.\.venv\Scripts\activate

# Instalar las librerías necesarias
pip install -r requirements.txt

# Ejecutar el Contador
python contador.py