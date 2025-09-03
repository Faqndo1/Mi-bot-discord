import discord
from discord.ext import commands

bot = commands.Bot(command_prefix='!', intents=discord.Intents.all())

@bot.event
async def on_ready():
    print(f'Conectado como {bot.user.name}')

@bot.command()
async def hola(ctx):
    await ctx.send('¡Hola! Soy tu bot de Discord.')

@bot.command()
async def chiste(ctx):
    await ctx.send('¡Por qué el pollo cruzó la calle? Para llegar al otro lado, jeje.')

bot.run(MTQxMjU5MTE1NjA2NzU2NTY4Mg.GNliEy.g1rKVDCQCgFRfvbyRpu1Mo9wB315JJI3nEf5UQ)