import os
import discord

TOKEN = os.environ["DISCORD_TOKEN"]

# Optional: comma-separated channel IDs to restrict the bot to.
# Leave CHANNEL_IDS unset to post in every channel the bot can see.
CHANNEL_IDS = {
    int(c) for c in os.environ.get("CHANNEL_IDS", "").split(",") if c.strip()
}

IMAGE_PATH = "divider.png"

# No privileged intents needed: the bot never reads message text.
intents = discord.Intents.default()
client = discord.Client(intents=intents)


@client.event
async def on_ready():
    print(f"Logged in as {client.user}")


@client.event
async def on_message(message: discord.Message):
    # Ignore all bots (including ourselves) so we never loop.
    if message.author.bot:
        return
    if CHANNEL_IDS and message.channel.id not in CHANNEL_IDS:
        return

    await message.channel.send(file=discord.File(IMAGE_PATH))


client.run(TOKEN)
