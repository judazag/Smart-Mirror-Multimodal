# yolo_detector.py
from ultralytics import YOLO
import cv2

# Cargar modelo YOLOv8. Puedes usar 'yolov8n-face.pt' si tienes uno específico para rostros
modelo = YOLO("yolov8n.pt")  # O 'yolov8n-face.pt' si lo descargaste

def detectar_rostros_yolo(frame):
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    resultados = modelo.predict(source=frame_rgb, conf=0.5, verbose=False)

    boxes = []
    for r in resultados:
        for box in r.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            cls = int(box.cls[0])
            # Si usas un modelo facial personalizado, puedes omitir esta verificación
            if cls == 0:  # Clase 'persona' (puedes eliminar esto si el modelo solo detecta caras)
                boxes.append((x1, y1, x2 - x1, y2 - y1))

    return boxes