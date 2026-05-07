# respuestas

# responses.py


def responder(intencion, mensaje, estado):

    # la funcion responder recibe:
    # - la intencion detectada en intents.py
    # - el mensaje original del usuario
    # - el estado actual del bot (memoria)

    # ------------------------------------------------
    # RECUPERAR CONTEXTO ANTERIOR
    # ------------------------------------------------

    # crear variable temporal con la ultima intencion
    # guardada en el estado del usuario

    intencion_anterior = estado["intencion_actual"]

    # ------------------------------------------------
    # CAPTURAR NOMBRE
    # ------------------------------------------------

    # si intents.py detecto que el usuario dijo su nombre

    if intencion == "nombre":

        # dividir el mensaje usando "me llamo"
        # ejemplo:
        # "me llamo juan"
        # resultado:
        # ["", " juan"]

        # [-1] toma el ultimo elemento
        # strip() elimina espacios
        # capitalize() pone primera letra mayuscula

        nombre = mensaje.split("me llamo")[-1].strip().capitalize()

        # guardar nombre en memoria
        estado["nombre"] = nombre

        # generar respuesta dinamica
        respuesta = f"Mucho gusto, {nombre} 👋 ¿en qué puedo ayudarte?"

    # ------------------------------------------------
    # CONTEXTO DE CONVERSACION
    # ------------------------------------------------

    # si anteriormente hablaban de servicios
    # y ahora no entiende el mensaje
    # el bot intenta continuar el contexto anterior

    elif intencion_anterior == "servicios" and intencion == "desconocido":

        respuesta = "¿Quieres que te explique más sobre nuestros servicios?"

    # ------------------------------------------------
    # RESPUESTAS BASE
    # ------------------------------------------------

    elif intencion == "saludo":

        # si el bot ya conoce el nombre
        # responde de forma personalizada

        if estado["nombre"]:

            respuesta = f"Hola {estado['nombre']} 👋 ¿cómo puedo ayudarte?"

        else:

            respuesta = "Hola 👋 ¿en qué puedo ayudarte?"

    # ------------------------------------------------
    # HORARIO
    # ------------------------------------------------

    elif intencion == "horario":

        respuesta = "🕒 Lunes a viernes de 8am a 6pm"

    # ------------------------------------------------
    # SERVICIOS
    # ------------------------------------------------

    elif intencion == "servicios":

        respuesta = """💼 Ofrecemos:

- Automatización
- Bots
- Desarrollo web

¿Cuál te interesa?"""

    # ------------------------------------------------
    # PRECIOS
    # ------------------------------------------------

    elif intencion == "precio":

        respuesta = "💰 Depende del servicio. ¿Qué necesitas exactamente?"

    # ------------------------------------------------
    # AGRADECIMIENTO
    # ------------------------------------------------

    elif intencion == "agradecimiento":

        respuesta = "Con gusto 😊"

    # ------------------------------------------------
    # MENSAJE DESCONOCIDO
    # ------------------------------------------------

    else:

        respuesta = "No entendí bien 🤔 ¿puedes reformularlo?"

    # ------------------------------------------------
    # ACTUALIZAR MEMORIA
    # ------------------------------------------------

    # guardar la ultima intencion detectada
    # para mantener contexto en el siguiente mensaje

    estado["intencion_actual"] = intencion

    # devolver respuesta al main.py

    return respuesta