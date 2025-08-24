import os
import discord
from discord.ext import commands
from dotenv import load_dotenv
from scheduled_jobs import scheduler, schedule_all_jobs, scheduled_messages, send_image_with_text

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

TOKEN = os.getenv("TOKEN")
CHANNEL_ID = int(os.getenv("CHANNEL_ID"))

@bot.event
async def on_ready():
    print(f"✅ Bot is online as {bot.user}")
    schedule_all_jobs(bot, CHANNEL_ID)
    scheduler.start()

@bot.command()
async def test(ctx):
    await ctx.send("🧪 Bot is working!")

@bot.command()
async def print(ctx):
    if scheduled_messages:
        message = scheduled_messages[0]
        try:
            await send_image_with_text(bot, ctx.channel.id, message)
            await ctx.send("✅ Sent the scheduled message.")
        except Exception as e:
            await ctx.send(f"❌ Failed to send image: {e}")
    else:
        await ctx.send("⚠️ No scheduled message found.")

from keep_alive import keep_alive
keep_alive()

bot.run(TOKEN)
