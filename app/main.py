from telethon import TelegramClient
from app.config import API_ID, API_HASH, PHONE, SESSION_NAME

client = TelegramClient(
    SESSION_NAME,
    API_ID,
    API_HASH
)

async def main():
    print("Pocket Story Manager Started!")
    print("Telegram connected successfully.")

with client:
    client.loop.run_until_complete(main())
    client.run_until_disconnected()
