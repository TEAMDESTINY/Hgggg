import os
import re
import time
from os import getenv
from dotenv import load_dotenv
from pyrogram import filters

load_dotenv()

# --- 🛠️ CORE SYSTEM CONFIG ---
API_ID = int(getenv("API_ID"))
API_HASH = getenv("API_HASH")
BOT_TOKEN = getenv("BOT_TOKEN")
TOKEN = BOT_TOKEN  # Music bot alias
MONGO_DB_URI = getenv("MONGO_DB_URI", getenv("MONGO_URI"))
START_TIME = time.time()

# --- 🆔 OWNER & SUDO CONFIG ---
OWNER_ID = int(getenv("OWNER_ID"))
SUDO_IDS = filters.user() 

# --- 📂 REPO & UPDATER ---
UPSTREAM_REPO = getenv("UPSTREAM_REPO", "https://github.com/TEAMDESTINY/PEACExMUSIC")
UPSTREAM_BRANCH = getenv("UPSTREAM_BRANCH", "master")
GIT_TOKEN = getenv("GIT_TOKEN", None)

# --- ☁️ HEROKU CONFIG ---
HEROKU_APP_NAME = getenv("HEROKU_APP_NAME")
HEROKU_API_KEY = getenv("HEROKU_API_KEY")

# --- 🎵 MUSIC BOT API & STREAMING ---
API_URL = getenv("API_URL", 'https://api.nexgenbots.xyz')
VIDEO_API_URL = getenv("VIDEO_API_URL", 'https://api.video.nexgenbots.xyz')
API_KEY = getenv("API_KEY", 'NONE')
SPOTIFY_CLIENT_ID = getenv("SPOTIFY_CLIENT_ID", None)
SPOTIFY_CLIENT_SECRET = getenv("SPOTIFY_CLIENT_SECRET", None)

# --- 🎵 MUSIC BOT CONSTANTS ---
DURATION_LIMIT_MIN = int(getenv("DURATION_LIMIT", 60))
def time_to_seconds(t):
    stringt = str(t)
    return sum(int(x) * 60**i for i, x in enumerate(reversed(stringt.split(":"))))
DURATION_LIMIT = int(time_to_seconds(f"{DURATION_LIMIT_MIN}:00"))

LOG_GROUP_ID = int(getenv("LOG_GROUP_ID"))
AUTO_LEAVING_ASSISTANT = bool(getenv("AUTO_LEAVING_ASSISTANT", False))
PLAYLIST_FETCH_LIMIT = int(getenv("PLAYLIST_FETCH_LIMIT", 25))
TG_AUDIO_FILESIZE_LIMIT = int(getenv("TG_AUDIO_FILESIZE_LIMIT", 104857600))
TG_VIDEO_FILESIZE_LIMIT = int(getenv("TG_VIDEO_FILESIZE_LIMIT", 2145386496))

# --- 💰 BAKA ECONOMY CONSTANTS ---
BOT_NAME = "𝐁ᴀᴋᴀ 💗"
REGISTER_BONUS = 50       
DAILY_BONUS = 1000        
BONUS_COOLDOWN = 12       
TAX_RATE = 0.10           

# --- ⚔️ GAME COSTS & LIMITS (Required for Ryan.py) ---
PROTECT_1D_COST = 100     
PROTECT_2D_COST = 500     
REVIVE_COST = 200         
WAIFU_PROPOSE_COST = 5000 
DIVORCE_COST = 2000
KILL_LIMIT_DAILY = 100    
ROB_LIMIT_DAILY = 200     
ROB_MAX_AMOUNT = 500000   

# --- 🖼️ ASSETS & IMAGES (FIXED: Added HELP_IMG_URL) ---
START_IMG_URL = getenv("START_IMG_URL", "https://files.catbox.moe/tzj121.jpg")
PING_IMG_URL = getenv("PING_IMG_URL", "https://files.catbox.moe/tzj121.jpg")
HELP_IMG_URL = getenv("HELP_IMG_URL", "https://files.catbox.moe/tzj121.jpg") # Fixed
WELCOME_IMG_URL = getenv("WELCOME_IMG_URL", "https://files.catbox.moe/tzj121.jpg")

PLAYLIST_IMG_URL = "https://files.catbox.moe/tzj121.jpg"
STATS_IMG_URL = "https://files.catbox.moe/tzj121.jpg"
TELEGRAM_AUDIO_URL = "https://files.catbox.moe/tzj121.jpg"
TELEGRAM_VIDEO_URL = "https://files.catbox.moe/tzj121.jpg"
STREAM_IMG_URL = "https://files.catbox.moe/tzj121.jpg"
SOUNCLOUD_IMG_URL = "https://files.catbox.moe/tzj121.jpg"
YOUTUBE_IMG_URL = "https://files.catbox.moe/tzj121.jpg"
SPOTIFY_ARTIST_IMG_URL = "https://files.catbox.moe/tzj121.jpg"
SPOTIFY_ALBUM_IMG_URL = "https://files.catbox.moe/tzj121.jpg"
SPOTIFY_PLAYLIST_IMG_URL = "https://files.catbox.moe/tzj121.jpg"

# --- 🔗 LINKS ---
SUPPORT_CHANNEL = getenv("SUPPORT_CHANNEL", "https://t.me/Yours_Soull")
SUPPORT_GROUP = getenv("SUPPORT_GROUP", "https://t.me/peaceXbots")
OWNER_LINK = getenv("OWNER_LINK", "https://t.me/oye_sparsh")
PRIVACY_LINK = getenv("PRIVACY_LINK", "https://telegra.ph/Privacy-Policy-for-DestinyxMusic-08-14")

# --- 🔄 SESSIONS ---
STRING1 = getenv("STRING_SESSION", None)
STRING2 = getenv("STRING_SESSION2", None)
STRING3 = getenv("STRING_SESSION3", None)
STRING4 = getenv("STRING_SESSION4", None)
STRING5 = getenv("STRING_SESSION5", None)

# --- 📊 MISC GLOBALS ---
BANNED_USERS = filters.user()
adminlist = {}
lyrical = {}
votemode = {}
autoclean = []
confirmer = {}

# --- 🛒 SHOP ITEMS ---
SHOP_ITEMS = [
    {"id": "stick", "name": "🪵 Stick", "price": 500, "type": "weapon", "buff": 0.01},
    {"id": "ak47", "name": "💥 AK-47", "price": 100000, "type": "weapon", "buff": 0.40},
    {"id": "deathnote", "name": "📓 Death Note", "price": 5000000, "type": "weapon", "buff": 0.60},
    {"id": "lambo", "name": "🏎️ Lamborghini", "price": 800000, "type": "flex", "buff": 0},
    {"id": "island", "name": "🏝️ Private Island", "price": 50000000, "type": "flex", "buff": 0}
]
