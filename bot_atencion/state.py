# memoria del usuario


# variable global que almacena el estado del usuario
# durante toda la ejecucion del programa

estado_usuario = {

    # nombre del usuario
    # inicialmente vacio

    "nombre": None,

    # ultima intencion detectada
    # sirve para mantener contexto

    "intencion_actual": None,

    # historial completo de la conversacion
    # se almacenan mensajes y respuestas

    "historial": []
}


# este diccionario permanece en memoria
# mientras el programa esta ejecutandose