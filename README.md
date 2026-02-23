# Smart Mirror Multimodal: AI-Powered Assistant

Este proyecto es un sistema de **Espejo Inteligente** que integra Visión Artificial y Procesamiento de Lenguaje Natural para una interacción humano-computador avanzada. El sistema no solo reconoce al usuario, sino que entiende su contexto emocional y responde mediante voz y cambios visuales dinámicos.

## Demostración en Video (Full Experience)
[![Watch the Demo](https://img.youtube.com/vi/TU_VIDEO_ID/0.jpg)](https://www.youtube.com/watch?v=TU_VIDEO_ID)
*Haz clic para ver el video con audio: Comandos de voz, respuestas del sistema y transiciones en tiempo real.*

## Funcionalidades en Acción
Aquí puedes ver los módulos principales del sistema funcionando de manera independiente:

| Análisis Facial & Emociones | Filtros de Visión Artifical |
|:---:|:---:|
| ![Análisis Facial](assets/analisis_facial.gif) | ![Filtros Dinámicos](assets/filtros.gif) |
| *Detección de edad, género y humor con DeepFace* | *Suite de 10 filtros procesados con OpenCV* |

| Interacción por Voz | Modos Día/Noche |
|:---:|:---:|
| ![Comandos de Voz](assets/voz.gif) | ![Cambio de Interfaz](assets/modos.gif) |
| *Reconocimiento de comandos y respuesta TTS* | *Adaptación de colores según ambiente y emoción* |

## Stack Tecnológico
- **IA & Visión:** YOLOv8 (Detección), DeepFace (Análisis), OpenCV (Filtros).
- **Voz:** Google Speech Recognition & Pyttsx3.
- **Interfaz:** PyQt5 con arquitectura Multithreading (para evitar latencia).
- **Hardware:** Raspberry Pi / Laptop, Monitor LED, Vidrio Bidireccional.

## Arquitectura de Software
El sistema utiliza un modelo de concurrencia donde la **GUI**, el **reconocimiento de voz** y el **procesamiento de imágenes** corren en hilos separados para garantizar que el video nunca se detenga mientras el espejo "piensa".



## Instalación Rápida
1. Clonar: `git clone https://github.com/tu-usuario/smart-mirror-multimodal.git`
2. Instalar dependencias: `pip install -r requirements.txt`
3. Ejecutar: `python src/main.py`

---
**Desarrollado por:** Juan Camilo Daza Gutiérrez
