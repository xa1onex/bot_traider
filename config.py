import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_IDS = [int(x) for x in os.getenv("ADMIN_IDS", "").split(",") if x]

# Default settings if not in DB
DEFAULT_LINK_TEXT = "Присоединиться к сообществу 🚀"
DEFAULT_LINK_URL = "https://t.me/example"
