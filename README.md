# 🪞 Smart Mirror Multimodal: Interacción Empática e Inteligencia Artificial

Este proyecto desarrolla un **Espejo Inteligente** capaz de comprender y responder a la voz y la emoción del usuario. A diferencia de los sistemas visuales convencionales, esta solución integra computación afectiva para crear una experiencia de usuario (UX) personalizada y envolvente.

## 📺 Evidencia de Funcionamiento
* **Video Demostrativo:** [Ver en Youtube](https://youtu.be/LjvK27SUABk)
* **Demos Rápidas:**
  
| Análisis Facial & Emoción | Filtros de Imagen (Matriz de Píxeles) |
|:---:|:---:|
| ![Análisis Facial](assets/GIF1.gif) | ![Filtros Dinámicos](assets/GIF2.gif) |

## 🚀 Justificación y Contexto
En la era de la IA, las interfaces deben ser más naturales. Este sistema cumple con los principios de **interacción humano-máquina (HCI)** al procesar simultáneamente:
1.  **Visión:** Detección y análisis biométrico.
2.  **Audio:** Procesamiento de comandos de lenguaje natural.
3.  **Afectividad:** Respuesta empática basada en el estado de ánimo.

## 🛠️ Stack Tecnológico e Integración (Talleres)
El proyecto consolida los conocimientos adquiridos en el curso mediante la integración de:

* **Visión Artificial:** YOLO para detección de rostros y OpenCV para gestión de video en vivo (Taller 1).
* **Procesamiento de Imágenes:** Implementación de filtros personalizados (Sepia, Lápiz, Térmico) tratando la imagen como una matriz de píxeles y aplicando convoluciones (Talleres 5 y 6).
* **Deep Learning:** Análisis de edad, género y emoción mediante la librería **DeepFace**.
* **Interfaces Multimodales:** Reconocimiento de voz local y sínteis de habla (TTS) con `speech_recognition` y `pyttsx3` (Talleres 2 y 3).
* **Diseño Visual:** Dashboard centralizado en **PyQt5** que adapta su colorimetría según la percepción emocional (Talleres 4 y 7).

## 🧠 Arquitectura y Funcionamiento
El sistema opera bajo una arquitectura modular y multihilo para garantizar fluidez:



1.  **Entrada:** Captura de frames (OpenCV) + Escucha activa (Microphone).
2.  **Procesamiento:** * Hilo A: Inferencia de YOLO y DeepFace sobre el rostro.
    * Hilo B: Análisis de comandos de voz para ejecutar acciones (filtros, hora, modos).
3.  **Salida:** Actualización de la GUI y respuesta auditiva empática.

## 📈 Conclusiones
* **Desafío Técnico:** La coordinación de hilos concurrentes para evitar bloqueos en la interfaz gráfica durante la inferencia de modelos pesados.
* **Potencial:** Aplicabilidad directa en domótica, salud mental (monitoreo de ánimo) y retail inteligente.

---
**Desarrollado por:** Juan Camilo Daza Gutiérrez  
*Ingeniería de Sistemas - Universidad Nacional de Colombia*
