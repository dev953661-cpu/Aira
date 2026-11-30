import discord
from discord.ext import commands
import os
import random

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} commands")
    except Exception as e:
        print(e)

# --- BASIC ---
@bot.tree.command(name="hi", description="Say Hi to Aira")
async def hi(interaction: discord.Interaction):
    await interaction.response.send_message(f"Hi {interaction.user.mention} cutie! 🥰 Aira is here!")

@bot.tree.command(name="hello", description="Say Hello to Aira")
async def hello(interaction: discord.Interaction):
    await interaction.response.send_message("Hellooo! Aira is here, miss me? 😘")

@bot.tree.command(name="ping", description="Check Aira's Ping")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(f"Pong! {round(bot.latency * 1000)}ms - Aira is fast fast! ⚡")

@bot.tree.command(name="howareyou", description="Ask Aira how she is")
async def howareyou(interaction: discord.Interaction):
    replies = ["I am good, and cute as always! 😎", "I am fine, just missing you! 🥺", "Mast hu, tum batao? 😍"]
    await interaction.response.send_message(random.choice(replies))

# --- TERE WALE SPECIAL ---
@bot.tree.command(name="iampro", description="I am pro?")
async def iampro(interaction: discord.Interaction):
    await interaction.response.send_message("who said? 🙅‍♀️")

@bot.tree.command(name="iamhungry", description="I am hungry")
async def iam_hungry(interaction: discord.Interaction):
    await interaction.response.send_message("same same 🥺🍕")

@bot.tree.command(name="tri9ple", description="TRI9PLE always")
async def tri9ple(interaction: discord.Interaction):
    await interaction.response.send_message("Always cooked 🤣🔥")

@bot.tree.command(name="supernova", description="Supernova")
async def supernova(interaction: discord.Interaction):
    await interaction.response.send_message("my goat ⚔️🐐")

@bot.tree.command(name="goodmorning", description="Good Morning to Aira")
async def goodmorning(interaction: discord.Interaction):
    await interaction.response.send_message("Iam lazy ehhh 😴")

@bot.tree.command(name="goodnight", description="Good Night to Aira")
async def goodnight(interaction: discord.Interaction):
    await interaction.response.send_message("I wanna play more xD 🎮")

# --- ROAST 15+ ---
@bot.tree.command(name="roast", description="Roast Someone")
async def roast(interaction: discord.Interaction, user: discord.Member):
    roasts = [    "Bhai leave it, you can't do it!",
    "Bhai your brain is on airplane mode!",
    "Bhai you are so slow, even a turtle will win!",
    "Bhai you better stay quiet, that's best!",
    "Bhai if laz... then understand, it's over!",
             ]
