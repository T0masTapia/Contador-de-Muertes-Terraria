# Terraria Death Counter (OCR Overlay) 💀

Este es un contador de muertes automatizado para Terraria desarrollado en Python. Utiliza **Visión Artificial (OCR)** para detectar mensajes de muerte en pantalla en tiempo real y mostrarlos en un overlay transparente sobre el juego.

## 🚀 Características
- **Reconocimiento Visual**: Detecta palabras clave como "matado", "murió", etc., usando EasyOCR.
- **Overlay Transparente**: El contador flota sobre el juego sin interrumpir la partida.
- **Persistencia**: Guarda el conteo en un archivo local para no perder el progreso.
- **Anti-Duplicado**: Sistema de cooldown para evitar conteos dobles por una sola muerte.

## 🛠️ Requisitos e Instalación

1. **Clonar el repositorio**:
   ```bash
   git clone [https://github.com/tu-usuario/terraria-death-counter.git](https://github.com/tu-usuario/terraria-death-counter.git)
   cd terraria-death-counter