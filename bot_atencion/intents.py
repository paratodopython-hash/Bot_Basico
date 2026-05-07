# detecta intención


def detectar_intencion(mensaje):

    # funcion que recibe el mensaje del cliente
    # es decir recibe un texto y devuelve una intencion

    # convertir todo el mensaje a minuscula
    # para evitar errores en la lectura
    mensaje = mensaje.lower()

    # ------------------------------------------------
    # SALUDO
    # ------------------------------------------------
    if any(p in mensaje for p in ["hola", "buenas", "hey"]):

        # p es una variable temporal
        # que recorre cada palabra de la lista

        return "saludo"

    # ------------------------------------------------
    # NOMBRE
    # ------------------------------------------------
    elif "me llamo" in mensaje:

        # detectar cuando el usuario dice su nombre

        return "nombre"

    # ------------------------------------------------
    # HORARIO
    # ------------------------------------------------
    elif any(p in mensaje for p in ["horario", "hora"]):

        # revisa si alguna palabra coincide
        # con el mensaje del cliente

        return "horario"

    # ------------------------------------------------
    # SERVICIOS
    # ------------------------------------------------
    elif any(p in mensaje for p in ["servicio", "ofrecen"]):

        return "servicios"

    # ------------------------------------------------
    # PRECIOS
    # ------------------------------------------------
    elif any(p in mensaje for p in ["precio", "cuanto", "vale"]):

        return "precio"

    # ------------------------------------------------
    # AGRADECIMIENTO
    # ------------------------------------------------
    elif any(p in mensaje for p in ["gracias"]):

        return "agradecimiento"

    # ------------------------------------------------
    # DESCONOCIDO
    # ------------------------------------------------
    else:

        # si no encuentra coincidencias
        # devuelve desconocido

        return "desconocido"