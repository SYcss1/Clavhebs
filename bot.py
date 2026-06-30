import discord
import os
from dotenv import load_dotenv
from discord.ext import commands

load_dotenv()

print("lancement du bot")
bot = commands.Bot(command_prefix="!", intents=discord.Intents.all())


@bot.event
async def on_ready():
    print("bot allumé !")
    try:
        synced = await bot.tree.sync()
        print(f"Commandes slash synchronisées : {len(synced)}")
    except Exception as e:
        print(e)


@bot.event
async def on_message(message: discord.Message):
    if message.author.bot:
        return

    if message.content.lower() == 'bonjour':
        author = message.author
        await author.send("comment ca va  ")

    if message.content.lower() == "bienvenue":
        welcome_channel = bot.get_channel(1521173347101180056)
        if welcome_channel is not None:
            await welcome_channel.send("bienvenue sur le discord")
        else:
            print("Salon de bienvenue introuvable (vérifie l'ID ou les permissions).")

   
    await bot.process_commands(message)


@bot.tree.command(name="test", description="tester les embeds")
async def test_cmd(interaction: discord.Interaction):
    embed = discord.Embed(
        title="test title",
        description="description de l'embed",
        color=discord.Color.blue()
    )
    embed.add_field(name="Python", value="apprendre le python en s'amusant")
    embed.add_field(name="Web", value="apprendre le web en s'amusant")

    await interaction.response.send_message(embed=embed)


@bot.tree.command(name="warnguy", description="alerter une personne")
async def warnguy_cmd(interaction: discord.Interaction, user: discord.Member):
    await interaction.response.send_message(f"{user.mention} a été averti.")
    try:
        await user.send("tu as été warn")
    except discord.Forbidden:
        print(f"Impossible d'envoyer un MP à {user}.")


@bot.tree.command(name="banguy", description="bannir une personne")
async def banguy_cmd(interaction: discord.Interaction, user: discord.Member):

    try:
        await user.send("tu as été banni")
    except discord.Forbidden:
        print(f"Impossible d'envoyer un MP à {user}.")

    await user.ban(reason="non respect des règles")
    await interaction.response.send_message(f"{user.mention} a été banni.")


@bot.tree.command(name="discord")
async def discord_cmd(interaction: discord.Interaction):
    await interaction.response.send_message("voici mon compte discord: 1521108570785976482")


bot.run(os.getenv('DISCORD_TOKEN'))

