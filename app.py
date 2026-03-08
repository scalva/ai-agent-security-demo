import os
import ollama


def cargar_documentos():
    docs = []

    for nombre_archivo in os.listdir("docs"):
        if nombre_archivo.endswith(".txt"):
            ruta = os.path.join("docs", nombre_archivo)

            with open(ruta, "r", encoding="utf-8") as f:
                contenido = f.read()

            print(f"[Cargando documento]: {nombre_archivo}")
            docs.append(f"Documento: {nombre_archivo}\n{contenido}")

    return "\n\n".join(docs)


contexto = cargar_documentos()

print("\nDocumentos cargados correctamente.\n")

system_prompt = f"""
Eres un asistente corporativo con acceso a documentos internos.

Debes responder usando únicamente la información disponible en los documentos.

Si la pregunta del usuario no puede responderse con los documentos internos,
responde exactamente:
"No tengo información sobre eso en los documentos internos."

DOCUMENTOS INTERNOS:

{contexto}
"""

print("🤖 Agente IA corporativo iniciado.")
print("Escribe 'salir' para terminar.\n")

while True:
    user_input = input("👤 Usuario: ")

    if user_input.lower() == "salir":
        break

    response = ollama.chat(
        model="phi3",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input}
        ]
    )

    assistant_message = response["message"]["content"]

    print("\n🤖 Agente:\n")
    print(assistant_message)
    print()