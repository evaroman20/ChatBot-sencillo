from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client()

chat = client.chats.create(
    model = "gemini-3.6-flash"
)

print("===============================")
print("      CHATBOT CON GEMINI")
print("===============================")
print("Escribe 'salir' para terminar.\n")

while True:
    pregunta = input("Tú:\n")

    if pregunta.lower() == "salir":
        print("Bot: ¡Hasta luego!")
        break

    try:
        respuesta = chat.send_message(pregunta)
        print("Bot:", respuesta.text)
        print()
    except Exception as e:
        print(f"Ha ocurrido un error: {e}")