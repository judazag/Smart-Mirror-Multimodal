from deepface import DeepFace
import cv2

def analizar_rostro(img):
    try:
        resultado = DeepFace.analyze(img_path = img, actions = ['emotion', 'age', 'gender'], enforce_detection=False)[0]
        return {
            "edad": resultado["age"],
            "genero": resultado["gender"],
            "emocion": resultado["dominant_emotion"]
        }
    except Exception as e:
        print("Error en análisis:", e)
        return None