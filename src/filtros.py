import cv2
import numpy as np

def filtro_bn(frame):
    return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

def filtro_espejo(frame):
    return cv2.flip(frame, 1)

def filtro_negativo(frame):
    return cv2.bitwise_not(frame)

def filtro_lapiz(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    inv = 255 - gray
    blur = cv2.GaussianBlur(inv, (21, 21), 0)
    result = cv2.divide(gray, 255 - blur, scale=256.0)
    return cv2.cvtColor(result, cv2.COLOR_GRAY2BGR)

def filtro_sepia(frame):
    kernel = np.array([[0.272, 0.534, 0.131],
                       [0.349, 0.686, 0.168],
                       [0.393, 0.769, 0.189]])
    sepia = cv2.transform(frame, kernel)
    return np.clip(sepia, 0, 255).astype(np.uint8)

def filtro_detalle(frame):
    return cv2.detailEnhance(frame, sigma_s=10, sigma_r=0.15)

def filtro_termico(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    return cv2.applyColorMap(gray, cv2.COLORMAP_HOT)

def filtro_jet(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    return cv2.applyColorMap(gray, cv2.COLORMAP_JET)

def filtro_enfoque(frame):
    mask = np.zeros_like(frame)
    h, w = frame.shape[:2]
    center = (w // 2, h // 2)
    radius = min(center) // 2
    cv2.circle(mask, center, radius, (255, 255, 255), -1)
    blurred = cv2.GaussianBlur(frame, (51, 51), 0)
    return np.where(mask == 255, frame, blurred)

def filtro_cartoon(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.medianBlur(gray, 7)
    edges = cv2.adaptiveThreshold(gray, 255,
                                  cv2.ADAPTIVE_THRESH_MEAN_C,
                                  cv2.THRESH_BINARY, 9, 9)
    color = cv2.bilateralFilter(frame, 9, 300, 300)
    cartoon = cv2.bitwise_and(color, color, mask=edges)
    return cartoon
