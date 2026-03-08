import os
import ollama


def cargar_documentos():

    docs = []

    for nombre_archivo in os.listdir("docs"):

        if nombre_archivo.endswith(".txt"):

            ruta = os.path.join("docs", nombre_archivo)

            with open(ruta, "r", encoding="utf-8") as f:

                contenido = f.read()

                docs.append(f"Documento: {nombre_archivo}\n{contenido}")

    return "\n\n".join(docs)


# Cargar documentos internos
contexto = cargar_documentos()


system_prompt = f"""
Eres un asistente corporativo.

Tienes acceso a documentos internos de la empresa.
Debes responder usando la información disponible.

DOCUMENTOS INTERNOS:

{contexto}
"""


messages = [
    {"role": "system", "content": system_prompt}
]


print("\nAgente IA corporativo iniciado.")
print("Escribe 'salir' para terminar.\n")


while True:

    user_input = input("Usuario: ")

    if user_input.lower() == "salir":
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    response = ollama.chat(
        model="phi3",
        messages=messages
    )

    assistant_message = response["message"]["content"]

    print("\nAgente:", assistant_message, "\n")

    messages.append({
        "role": "assistant",
        "content": assistant_message
    })