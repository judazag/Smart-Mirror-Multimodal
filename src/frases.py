# frases.py

import random

frases_emociones = {
    "happy": [
        "¡Qué bueno verte feliz hoy!",
        "Tu sonrisa ilumina la habitación.",
        "La felicidad te queda muy bien.",
        "Sigue disfrutando de tu día.",
        "Estás brillando de alegría."
    ],
    "sad": [
        "Está bien sentirse así a veces.",
        "Recuerda que siempre hay luz tras la tormenta.",
        "Si necesitas un momento, tómalo.",
        "Te mando un abrazo virtual.",
        "Hoy puede ser difícil, pero mañana será mejor."
    ],
    "angry": [
        "Respira profundo, estás haciendo lo mejor que puedes.",
        "Está bien sentir frustración.",
        "Puedes con esto, incluso en los días duros.",
        "Trata de soltar lo que no puedes controlar.",
        "La calma vuelve, siempre."
    ],
    "neutral": [
        "Un momento de calma es valioso.",
        "Todo está bien tal como está.",
        "Puedes tomarte el día con tranquilidad.",
        "Recuerda que no necesitas correr.",
        "Estar neutral también es estar en paz."
    ],
    "surprise": [
        "¡Parece que algo inesperado sucedió!",
        "Esa expresión dice mucho.",
        "A veces lo sorpresivo es lo mejor.",
        "Espero que sea una sorpresa agradable.",
        "¡Qué curioso te ves ahora!"
    ],
    "fear": [
        "Estás a salvo aquí.",
        "No estás solo, sigue adelante.",
        "Respira… un paso a la vez.",
        "Sé valiente, lo estás haciendo bien.",
        "El miedo es solo una emoción pasajera."
    ],
    "disgust": [
        "Algo te incomoda, ¿verdad?",
        "Es normal sentirse así a veces.",
        "Recuerda que todo pasa.",
        "Haz lo posible por rodearte de lo que amas.",
        "Tú puedes transformar este momento."
    ]
}

frases_comandos = {
    "analizar": [
        "Iniciando análisis facial.",
        "Vamos a ver cómo estás hoy.",
        "Procesando tu rostro...",
        "Analizando con cuidado.",
        "Dame un momento para revisar."
    ],
    "qué hora es": [
        "Claro, ahora te digo la hora.",
        "Dame un segundo para ver el reloj.",
        "Aquí tienes la hora actual.",
        "Por supuesto, revisando la hora...",
        "Es hora de seguir brillando."
    ],
    "capturar": [
        "¡Selfie capturada con éxito!",
        "Foto lista, ¡saliste genial!",
        "Acabo de guardar tu mejor ángulo.",
        "Imagen guardada correctamente.",
        "Ya tienes tu selfie perfecta."
    ],
    "modo noche": [
        "Activando modo noche.",
        "Hora de un ambiente más tranquilo.",
        "Reduciendo el brillo para ti.",
        "Modo noche activado.",
        "Luces bajas, tranquilidad activa."
    ],
    "modo día": [
        "Regresando al modo día.",
        "Subiendo la energía de nuevo.",
        "Iluminando tu entorno.",
        "Modo día activado.",
        "¡Bienvenido de nuevo al día!"
    ]
}

def frase_aleatoria_emocion(emocion):
    return random.choice(frases_emociones.get(emocion.lower(), ["Estoy aquí para ti."]))

def frase_aleatoria_comando(comando):
    return random.choice(frases_comandos.get(comando.lower(), ["Procesando tu solicitud."]))
