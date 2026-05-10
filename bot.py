import os
import discord
from discord import app_commands
from deep_translator import GoogleTranslator

intents = discord.Intents.default()

client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)

@client.event
async def setup_hook():
    await tree.sync()

@client.event
async def on_ready():
    print(f"Connecté en tant que {client.user}")

@tree.context_menu(name="Translate to French")
async def translate(interaction: discord.Interaction, message: discord.Message):

    try:

        if not message.content:

            await interaction.response.send_message(
                "Message vide ❌",
                ephemeral=True
            )
            return

        translated = GoogleTranslator(
            source='auto',
            target='fr'
        ).translate(message.content)

        await interaction.response.send_message(
            f"🇫🇷 Traduction :\n\n{translated}",
            ephemeral=True
        )

    except Exception as e:

        print(e)

        await interaction.response.send_message(
            "Erreur de traduction ❌",
            ephemeral=True
        )

client.run(os.getenv("DISCORD_TOKEN"))