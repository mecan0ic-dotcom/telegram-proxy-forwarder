import re
import asyncio
from telethon import TelegramClient

# ====== تنظیمات ======
API_ID = 33095941
API_HASH = "489043e8c02d437d310d0c24abe4f55e"

SOURCE = "@DailyV2Proxy"
DEST = "@HelpWe1"

client = TelegramClient("session", API_ID, API_HASH)

# فقط لینک‌های کانفیگ
pattern = r"(vless://\S+|vmess://\S+|trojan://\S+|ss://\S+|hy2://\S+|tuic://\S+)"

seen = set()

async def run():
    await client.start()

    while True:
        async for msg in client.iter_messages(SOURCE, limit=10):
            if not msg.message:
                continue

            configs = re.findall(pattern, msg.message)

            for cfg in configs:
                clean = cfg.split("#")[0] + "# @HelpWe1"

                # جلوگیری از ارسال تکراری
                if clean in seen:
                    continue

                seen.add(clean)

                await client.send_message(DEST, clean)

        await asyncio.sleep(60)  # هر 60 ثانیه

with client:
    client.loop.run_until_complete(run())
