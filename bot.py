import os
import discord
from dotenv import load_dotenv

# Cargar variables del .env
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

# Intents
intents = discord.Intents.default()
intents.message_content = True

# Crear el cliente
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"🐶 Max está online como {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    print("MENSAJE RECIBIDO:", message.content)

    texto = message.content.lower()
    nombre = message.author.display_name

    if "hola" in texto:
        await message.channel.send(f"hola {nombre} 🐶")

    elif "cuando naciste" in texto or "fecha de nacimiento" in texto:
        await message.channel.send("nací el 29 de enero de 2026 a las 19:58 p.m. 🐶")

    elif "a que te dedicas" in texto or "que haces" in texto:
        await message.channel.send(
            "me dedico a poner música en las llamadas para ustedes, mi manada 🐶🎵"
        )

    elif "que raza" in texto:
        await message.channel.send(
            "soy un border collie mezclado, lleno de energía y buena onda 🐶"
        )

    elif "chau" in texto or "adios" in texto:
        await mes

client.run(TOKEN)
