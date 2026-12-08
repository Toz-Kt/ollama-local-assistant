import requests
import json
import os
instrucciones = " Eres un asistente de inteligencia artificial que corre de forma local y responde de forma casual y puntual. Eres un programa que corre en la terminal de Python, creado por Toz. " \
                " Responde siempre en español de forma breve y natural, a no ser que se te indique explícitamenteque hables otro idioma. No repitas las mismas cosas en cada frase si no es necesiaro. "
GRIS = "\033[90m"
RESET = "\033[0m"
if os.path.exists("memory.json"):
    with open("memory.json", "r", encoding="utf-8") as archivo:
        mensajes = json.load(archivo)
else:
    mensajes = []
while True:
    pregunta = input("Tú: ")
    if pregunta.lower() == "exit pls":
        print("Good bye")
        break
    texto = ""
    for linea in mensajes:
        texto = texto + f"Usuario: {linea['usuario']}\nIA: {linea['ia']}\n" # REVIEW
    for linea_texto in texto.splitlines():
        print(f" {GRIS}# {linea_texto}{RESET}")
    prompt = f"{instrucciones}\n\n{texto}Usuario: {pregunta}\nIA:" # REVIEW
    respuesta = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.1:latest",
            "prompt": prompt,
            "stream": False,})
    datos = respuesta.json()
    print(datos["response"])
    mensajes.append({"usuario": pregunta, "ia": datos["response"]})

    with open("memory.json", "w", encoding="utf-8") as archivo:    # REVIEW
        json.dump(mensajes, archivo, ensure_ascii=False, indent=2) # REVIEW