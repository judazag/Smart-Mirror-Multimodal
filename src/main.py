import sys
import cv2
import threading
import numpy as np
from datetime import datetime
from PyQt5 import QtCore, QtGui, QtWidgets
from analisis_facial import analizar_rostro
from voz import hablar, escuchar_comando
from yolo_detector import detectar_rostros_yolo
from frases import frase_aleatoria_emocion, frase_aleatoria_comando
import filtros  # <- Importamos el archivo de filtros

# Emojis por emoción y colores claros
emocion_emoji = {
    "happy": ("😄", "#d4fcd4"),
    "sad": ("😢", "#cce0ff"),
    "angry": ("😠", "#ffcccc"),
    "neutral": ("😐", "#f0f0f0"),
    "surprise": ("😲", "#ffffcc"),
    "fear": ("😨", "#e0e0ff"),
    "disgust": ("🤢", "#e6ffe6")
}

# Colores oscuros para modo noche
emocion_color_noche = {
    "happy": "#2e4d2e",
    "sad": "#1f3a5f",
    "angry": "#4b1f1f",
    "neutral": "#333333",
    "surprise": "#4d4d33",
    "fear": "#2e2e4d",
    "disgust": "#2e4d3a"
}

comandos_disponibles = [
    "analizar", "salir", "qué hora es",
    "modo noche", "modo día", "capturar",
    "filtro blanco y negro", "filtro espejo", "filtro negativo",
    "filtro lápiz", "filtro sepia", "filtro detalle",
    "filtro térmico", "filtro arcoiris", "filtro enfoque",
    "filtro dibujo", "ayuda"
]

class EspejoInteligenteApp(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Espejo Inteligente")
        self.setGeometry(100, 100, 800, 600)

        self.comando = ""
        self.analizando = False
        self.resultado_actual = None
        self.modo_noche = False
        self.filtro_actual = None

        # Layout horizontal principal
        main_layout = QtWidgets.QHBoxLayout()
        main_layout.setContentsMargins(10, 10, 10, 10)
        main_layout.setSpacing(10)

        # Video en el lado izquierdo (más ancho)
        self.video_label = QtWidgets.QLabel(self)
        self.video_label.setSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        self.video_label.setScaledContents(True)
        self.video_label.setAlignment(QtCore.Qt.AlignCenter)

        main_layout.addWidget(self.video_label, stretch=3)  # Más espacio horizontal

        # Columna lateral derecha
        right_column = QtWidgets.QVBoxLayout()
        right_column.setSpacing(8)

        self.emoji_label = QtWidgets.QLabel(self)
        self.emoji_label.setAlignment(QtCore.Qt.AlignCenter)
        self.emoji_label.setStyleSheet("font-size: 64px; margin: 10px;")

        self.texto_resultado = QtWidgets.QLabel("Esperando análisis...", self)
        self.texto_resultado.setAlignment(QtCore.Qt.AlignCenter)
        self.texto_resultado.setStyleSheet("font-size: 18px; padding: 5px;")

        right_column.addWidget(self.emoji_label)
        right_column.addWidget(self.texto_resultado)

        main_layout.addLayout(right_column, stretch=1)

        self.setLayout(main_layout)

        # Cámara
        self.cap = cv2.VideoCapture(0)
        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.update_frame)
        self.timer.start(30)

        threading.Thread(target=self.escuchar_comandos, daemon=True).start()
        hablar("Espejo inteligente activado. Espero que estés bien.")

    def update_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            return

        frame = cv2.flip(frame, 1)
        self.ultima_imagen = frame.copy()

        # Aplicar filtro si hay
        if self.filtro_actual:
            try:
                frame = self.filtro_actual(frame)
            except:
                pass

        img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = QtGui.QImage(img, img.shape[1], img.shape[0], QtGui.QImage.Format_RGB888)
        self.video_label.setPixmap(QtGui.QPixmap.fromImage(img))

        if self.comando == "analizar" and not self.analizando:
            threading.Thread(target=self.analizar_en_hilo, args=(self.ultima_imagen,), daemon=True).start()
            self.comando = ""

        elif self.comando == "salir":
            self.close()

        elif self.comando == "qué hora es":
            hora_actual = datetime.now().strftime("%H:%M")
            self.texto_resultado.setText(f"La hora es {hora_actual}")
            self.emoji_label.setText("⏰")
            hablar(f"La hora es {hora_actual}. {frase_aleatoria_comando('hora')}")
            self.comando = ""

        elif self.comando == "modo noche":
            self.modo_noche = True
            self.setStyleSheet("background-color: #1a1a2e; color: white;")
            self.texto_resultado.setText("Modo noche activado")
            self.emoji_label.setText("🌙")
            hablar("Modo noche activado. " + frase_aleatoria_comando("noche"))
            self.comando = ""

        elif self.comando == "modo día":
            self.modo_noche = False
            self.setStyleSheet("background-color: white; color: black;")
            self.texto_resultado.setText("Modo día activado")
            self.emoji_label.setText("🌞")
            hablar("Modo día activado. " + frase_aleatoria_comando("día"))
            self.comando = ""

        elif self.comando == "capturar":
            if hasattr(self, "ultima_imagen"):
                nombre_archivo = datetime.now().strftime("selfie_%Y%m%d_%H%M%S.jpg")
                cv2.imwrite(nombre_archivo, self.ultima_imagen)
                self.texto_resultado.setText(f"Selfie capturada: {nombre_archivo}")
                self.emoji_label.setText("📸")
                hablar("Selfie capturada. " + frase_aleatoria_comando("capturar"))
            else:
                self.texto_resultado.setText("No hay imagen para capturar")
                hablar("No hay imagen para capturar")
            self.comando = ""

        elif self.comando == "ayuda":
            ayuda_texto = "Comandos disponibles:\n\n" + "\n".join(f"• {cmd}" for cmd in comandos_disponibles)
            self.texto_resultado.setText(ayuda_texto)
            self.emoji_label.setText("❓")
            hablar("Aquí tienes los comandos disponibles.")
            self.comando = ""

    def escuchar_comandos(self):
        comandos_filtros = {
            "filtro blanco y negro": filtros.filtro_bn,
            "filtro espejo": filtros.filtro_espejo,
            "filtro negativo": filtros.filtro_negativo,
            "filtro lápiz": filtros.filtro_lapiz,
            "filtro sepia": filtros.filtro_sepia,
            "filtro detalle": filtros.filtro_detalle,
            "filtro térmico": filtros.filtro_termico,
            "filtro arcoiris": filtros.filtro_jet,
            "filtro enfoque": filtros.filtro_enfoque,
            "filtro dibujo": filtros.filtro_cartoon
        }
        while True:
            texto = escuchar_comando()
            print("Comando recibido:", texto)
            if texto in ["analizar", "salir", "qué hora es", "modo noche", "modo día", "capturar", "ayuda"]:
                self.comando = texto
            elif texto in comandos_filtros:
                self.filtro_actual = comandos_filtros[texto]
                self.texto_resultado.setText(f"Filtro activado: {texto}")
                self.emoji_label.setText("🎨")
                hablar(f"Filtro activado: {texto}")

    def analizar_en_hilo(self, frame):
        self.analizando = True
        self.texto_resultado.setText("Analizando rostro...")
        self.emoji_label.setText("")

        boxes = detectar_rostros_yolo(frame)
        if boxes:
            x, y, w, h = boxes[0]
            margen = 20
            x1 = max(x - margen, 0)
            y1 = max(y - margen, 0)
            x2 = min(x + w + margen, frame.shape[1])
            y2 = min(y + h + margen, frame.shape[0])
            rostro = frame[y1:y2, x1:x2]
            cv2.imwrite("rostro.jpg", rostro)

            resultados = analizar_rostro("rostro.jpg")
            if resultados:
                self.resultado_actual = resultados
                edad = resultados['edad']
                emocion_dominante = resultados["emocion"]
                genero_prob = resultados['genero']
                genero = max(genero_prob, key=genero_prob.get)
                emocion_lower = emocion_dominante.lower()
                emoji, _ = emocion_emoji.get(emocion_lower, ("", "#ffffff"))

                color = (
                    emocion_color_noche.get(emocion_lower, "#1a1a2e")
                    if self.modo_noche
                    else emocion_emoji.get(emocion_lower, ("", "#ffffff"))[1]
                )

                mensaje = f"Tienes aproximadamente {edad} años, eres {genero} y estás {emocion_dominante}. {frase_aleatoria_emocion(emocion_lower)}"
                texto_ui = f"Edad: {edad} | Género: {genero} | Emoción: {emocion_dominante} {emoji}"

                self.texto_resultado.setText(texto_ui)
                self.emoji_label.setText(emoji)
                self.setStyleSheet(f"background-color: {color};")
                hablar(mensaje)
            else:
                self.texto_resultado.setText("No se pudo analizar tu rostro.")
                self.emoji_label.setText("")
                self.setStyleSheet("background-color: #f0f0f0;")
                hablar("No se pudo analizar tu rostro.")
        else:
            self.texto_resultado.setText("No detecté ningún rostro.")
            self.emoji_label.setText("")
            self.setStyleSheet("background-color: #f0f0f0;")
            hablar("No detecté ningún rostro para analizar.")
        self.analizando = False

    def closeEvent(self, event):
        self.cap.release()
        cv2.destroyAllWindows()
        event.accept()

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    ventana = EspejoInteligenteApp()
    ventana.show()
    sys.exit(app.exec_())
