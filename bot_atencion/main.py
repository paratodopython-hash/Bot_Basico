# importar funciones y estado global del bot
from intents import detectar_intencion
from responses import responder
from state import estado_usuario


# función principal que controla el flujo del chat
def iniciar_chat():

    print("🤖 Bot iniciado (escribe 'salir' para terminar)\n")

    # bucle infinito para mantener la conversación activa
    while True:

        # mensaje del usuario
        user = input("Cliente: ")

        # finalizar conversación
        if user.lower() == "salir":
            print("Bot: ¡Hasta luego! 👋")
            break

        # -----------------------------
        # 1. detectar intención
        # -----------------------------
        intencion = detectar_intencion(user)

        # -----------------------------
        # 2. generar respuesta
        # -----------------------------
        respuesta = responder(
            intencion,
            user,
            estado_usuario
        )

        # -----------------------------
        # 3. guardar historial
        # -----------------------------
        estado_usuario["historial"].append({

            # mensaje original del usuario
            "usuario": user,

            # intención detectada
            "intencion": intencion,

            # respuesta generada por el bot
            "respuesta": respuesta
        })

        # -----------------------------
        # 4. mostrar respuesta
        # -----------------------------
        print("Bot:", respuesta)


# punto de entrada principal del programa
if __name__ == "__main__":
    iniciar_chat()