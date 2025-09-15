import requests
import pyttsx3
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')


@bot.command()
async def dato_voz(ctx):
    

    def dato_aleatorio():
        url="https://uselessfacts.jsph.pl/api/v2/facts/random"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return data.get("text", "No se encontró el atributo text.")
        else:
            return "Error al buscar el atributo text."    
    engine = pyttsx3.init()
    rate = engine.getProperty('rate')   # getting details of current speaking rate
    engine.setProperty('rate', 100)     # setting up new voice rate

    dato = dato_aleatorio()
    print(dato)

    engine.say(dato)
    engine.say('My current speaking rate is ' + str(rate))
    engine.runAndWait()
    engine.stop   
    
    



bot.run("token del bot")
