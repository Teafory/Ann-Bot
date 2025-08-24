from datetime import datetime
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import pytz
import discord
import os

scheduler = AsyncIOScheduler()

# List pesan terjadwal (dalam zona waktu lokal WIB)

scheduled_messages = [
    {
        "send_time_wib": datetime(2025, 8, 23, 15, 5),  # 2025, Bulan, Tgl, 19:30 WIB
            "text": (
                "**🏆 Trivia Cup Spotlight: Weekly Recap\n**"
                "This week had it all: blazing hot streaks, comeback wins, new faces breaking in, and veterans reminding everyone why they’re champions. From record-setting performances to fresh debut runs, the Cup delivered nonstop action and drama on the leaderboard.\n\n"
                "🔥 Highlights\n"
                "▶️ nomoretalk’s Hot Streak: Opened the week on fire, storming Monday’s leaderboard with a massive Cup TQ 49.01. Added another win on Wednesday and Friday, already his 4th Trivia Cup victory.\n"
                "▶️ OWLStein Strikes Back: Took control on Tuesday with Cup TQ 34.48, proving his resilience and reminding everyone he’s a multi-time champion.\n"
                "▶️ EXEXUTOR’s Surge: Bounced from a benched roster on Monday to nearly taking 1st place midweek (Cup TQ 36.60) before being edged out, and still managed to hold Thursday’s top spot for a while with Cup TQ 33.42.\n"
                "▶️ Emkay01’s Consistency: Stayed in contention throughout the week, then sealed Thursday’s crown with Cup TQ 43.20, reinforcing his reputation as one of the toughest to beat.\n"
                "▶️ HeroDot’s Persistence: Maintained steady pressure with multiple podiums, peaking Tuesday at Cup TQ 40.19 before stabilizing in the mid-top ranks.\n"
                "▶️ Greanseal’s Fight: Never far from the leaders, battling every day and finishing consistently inside the upper pack.\n"
                "▶️ Newcomer Spotlight: maradenzks debuted Monday with Cup TQ 13.60, showing early promise in his first Trivia Cup appearance.\n"
                "▶️ Riceman Joins the Hunt: Cracked into the leaderboard Thursday with Cup TQ 3.17, aiming to build momentum moving forward.\n\n"
                "⚠️ Market Update\n"
                "✅ Emkay01’s NFT is currently listed on the Transfer Market for 3 USDC by OWLStein.\n\n"
                "🎯 The momentum shifts are real. From newcomers like maradenzks to veterans like Emkay01, anything can happen next week with twists, upsets, and maybe even a brand-new champion."


        ),
        "image_url": "https://i.postimg.cc/MprXDsCz/Trivia-Cup-Spotlight-Weekly-Recap.png"

    },
    # Tambahkan pesan terjadwal lainnya jika diperlukan
    {
        "send_time_wib": datetime(2025, 8, 23, 21, 00),  # 2025, Bulan, Tgl, 19:30 WIB
            "text": (
                "**📰 Trivia Cup Buy-Up Recap\n**"
                "Winning the Trivia Cup isn’t just bragging rights. Our champs scored NFT Buy-Ups from OWLStein, earning USDC royalties sent to their wallet.\n\n"
                "🏅 nomoretalk made waves this week, securing his 4th Trivia Cup win and landing three NFT Buy-Ups, earning a total of 32.71 USDC in royalties.\n"
                "1️⃣ 6.24 USDC. 🔗 Verify on-chain: https://basescan.org/tx/0xe456bcbfbab78ed9aa7401b3dcb2ec23fa9cc3cbc141975fe37e848b03f3ec77\n"
                "2️⃣ 10.32 USDC 🔗 Verify on-chain: https://basescan.org/tx/0xc099e840db2beb591144cb41ed97f1121a003c59715a85fb077e9a201d665cbb\n"
                "3️⃣ 16.15 USDC 🔗 Verify on-chain: https://basescan.org/tx/0x547ee04fb05f19802336f413720466b5b7f6e275d3e3914f4d6345adc9699ce2\n\n"
                "🏅 Emkay01 earned 21.65 USDC in royalties.\n"
                "🔗 Verify on-chain: https://basescan.org/tx/0x70ea39014e54976109b2fe0f38d377b48c3ec7dc5cb370bc620b7ddadff3b778\n\n"
                "💰 From quiz wins to on-chain royalties, every Trivia Cup matters"


        ),
        "image_url": "https://i.postimg.cc/DfjVmtLf/Trivia-Cup-Buy-up-Recap.png"

    },
    # Tambahkan pesan terjadwal lainnya jika diperlukan
    {
        "send_time_wib": datetime(2025, 8, 24, 15, 00),  # 2025, Bulan, Tgl, 19:30 WIB
            "text": (
                "**🎯 Turn Trivia Cup Glory Into Royalties\n**"
                "Every Trivia Cup crown comes with NFT Buy-Ups from OWLStein, turning your victory into USDC royalties.\n\n"
                "💰 USDC royalties straight to your wallet\n"
                "🎁 Extra airdrop bonus (1 USDC = 100 pts)\n"
                "🌟 Champion spotlight in the community\n\n"
                "Recent Buy-Up Spotlight:\n"
                "✅ nomoretalk earned a total of 32.71 USDC in royalties.\n"
                "✅ Emkay01 earned 21.65 USDC in royalties.\n"
                "🔗 Fully verifiable on BaseScan\n\n"
                "🚀 Play Hard, Win Trivia Cup, Earn More"


        ),
        "image_url": "https://i.postimg.cc/C5QtHxqC/Sunday-Post.png"

    },
    
]

# Fungsi untuk mengirim pesan bergambar (bukan embed)
async def send_image_with_text(bot, channel_id, message_data):
    channel = bot.get_channel(channel_id)
    if channel:
        file = discord.File(fp=await download_image(message_data["image_url"]), filename="image.png")
        await channel.send(content=message_data["text"], file=file)
    else:
        print("❌ Channel not found.")

# Fungsi bantu: unduh gambar dari URL
async def download_image(url):
    import aiohttp
    import io
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            if resp.status != 200:
                raise Exception(f"Failed to download image: {resp.status}")
            data = await resp.read()
            return io.BytesIO(data)

# Penjadwalan semua pesan
def schedule_all_jobs(bot, channel_id):
    wib = pytz.timezone("Asia/Jakarta")
    for msg in scheduled_messages:
        send_time_utc = wib.localize(msg["send_time_wib"]).astimezone(pytz.utc)
        scheduler.add_job(
            send_image_with_text,
            "date",
            run_date=send_time_utc,
            args=[bot, channel_id, msg]
        )

# Ekspor untuk digunakan di main.py
__all__ = ["scheduled_messages", "scheduler", "schedule_all_jobs", "send_image_with_text"]
