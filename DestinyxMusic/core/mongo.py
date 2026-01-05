import random
import time
from datetime import datetime
from motor.motor_asyncio import AsyncIOMotorClient
from pymongo import ASCENDING
from config import MONGO_DB_URI
from ..logging import LOGGER

LOGGER(__name__).info("ᴄᴏɴɴᴇᴄᴛɪɴɢ ᴛᴏ ᴛʜᴇ ᴜɴɪғɪᴇᴅ ᴍᴏɴɢᴏ ᴅᴀᴛᴀʙᴀsᴇ...")

try:
    _mongo_async_ = AsyncIOMotorClient(MONGO_DB_URI)
    mongodb = _mongo_async_.Yukki # Music Bot Data
    DestinyxMusicdb = _mongo_async_.DestinyxMusicbot_db # Economy Bot Data
    LOGGER(__name__).info("✅ sᴜᴄᴄᴇssғᴜʟʟʏ ᴍᴇʀɢᴇᴅ ᴍᴜsɪᴄ ᴀɴᴅ ᴇᴄᴏɴᴏᴍʏ ᴅᴀᴛᴀʙᴀsᴇs.")
except Exception as e:
    LOGGER(__name__).error(f"ғᴀɪʟᴇᴅ ᴛᴏ ᴄᴏɴɴᴇᴄᴛ ᴛᴏ ᴅᴀᴛᴀʙᴀsᴇ: {e}")
    exit()

# --- COLLECTIONS ---
playlistdb = mongodb.playlist
users_collection = DestinyxMusicdb.users
groups_collection = DestinyxMusicdb.groups
chatbot_collection = DestinyxMusicdb.chatbot

# --- 👤 ECONOMY & USER LOGIC (ASYNC VERSION) ---

async def ensure_user(user):
    """ᴇᴄᴏɴᴏᴍʏ ʙᴏᴛ ᴋɪ ᴇɴsᴜʀᴇ_ᴜsᴇʀ ʟᴏɢɪᴄ"""
    await users_collection.update_one(
        {"user_id": user.id},
        {
            "$setOnInsert": {
                "user_id": user.id,
                "balance": 500,
                "kills": 0,
                "status": "alive",
                "waifus": [],
                "inventory": [],
                "protection": None,
                "created_at": datetime.utcnow()
            },
            "$set": {
                "name": user.first_name,
                "username": user.username.lower() if user.username else None
            }
        },
        upsert=True
    )
    return await users_collection.find_one({"user_id": user.id})

async def update_balance(user_id: int, amount: int):
    """ᴜsᴇʀ ᴋᴇ ʙᴀʟᴀɴᴄᴇ ᴍᴇɪɴ ᴄᴏɪɴs ᴀᴅᴅ/ʀᴇᴍᴏᴠᴇ ᴋᴀʀɴᴇ ᴋᴇ ʟɪʏᴇ"""
    await users_collection.update_one(
        {"user_id": user_id},
        {"$inc": {"balance": amount}},
        upsert=True
    )

async def get_balance(user_id: int):
    """ᴜsᴇʀ ᴋᴀ ᴄᴜʀʀᴇɴᴛ ʙᴀʟᴀɴᴄᴇ ɴɪᴋᴀʟɴᴇ ᴋᴇ ʟɪʏᴇ"""
    user = await users_collection.find_one({"user_id": user_id})
    return user.get("balance", 0) if user else 0

# --- 🎵 MUSIC & PLAYLIST LOGIC ---

async def get_playlist(user_id: int, name: str):
    """sᴘᴇᴄɪғɪᴄ ᴘʟᴀʏʟɪsᴛ fetch ᴋᴀʀɴᴇ ᴋᴇ ʟɪʏᴇ"""
    playlist = await playlistdb.find_one({"user_id": user_id, "name": name.lower()})
    return playlist.get("songs", []) if playlist else []

async def save_playlist(user_id: int, name: str, songs: list):
    """ᴘʟᴀʏʟɪsᴛ sᴀᴠᴇ ᴋᴀʀᴇɪɴ ᴀᴜʀ ᴛᴏᴋᴇɴ ɢᴇɴᴇʀᴀᴛᴇ ᴋᴀʀᴇɪɴ"""
    existing = await playlistdb.find_one({"user_id": user_id, "name": name.lower()})
    token = existing.get("token") if existing else str(random.randint(100, 999))
    
    await playlistdb.update_one(
        {"user_id": user_id, "name": name.lower()},
        {"$set": {"songs": songs, "token": token}},
        upsert=True
    )
    return token

async def get_playlist_by_token(token: str):
    """ᴛᴏᴋᴇɴ sᴇ ᴘʟᴀʏʟɪsᴛ ᴅʜᴜɴᴅɴᴇ ᴋᴇ ʟɪʏᴇ"""
    return await playlistdb.find_one({"token": str(token)})

async def get_user_playlists(user_id: int):
    """ᴜsᴇʀ ᴋɪ sᴀʙʜɪ ᴘʟᴀʏʟɪsᴛs ᴋɪ ʟɪsᴛ"""
    playlists = await playlistdb.find({"user_id": user_id}).to_list(length=100)
    return [{"name": p["name"], "token": p.get("token", "ɴ/ᴀ")} for p in playlists if "name" in p]

# --- 🏰 GROUP & ACTIVITY LOGIC ---

async def update_group_activity(chat_id, title=None):
    """ɢʀᴏᴜᴘ ᴀᴄᴛɪᴠɪᴛʏ ᴀᴜʀ ᴛʀᴇᴀsᴜʀʏ ᴜᴘᴅᴀᴛᴇ"""
    await groups_collection.update_one(
        {"chat_id": chat_id},
        {
            "$inc": {"daily_activity": 1, "weekly_activity": 1, "treasury": 10},
            "$set": {"last_active": int(time.time()), "title": title} if title else {"$set": {"last_active": int(time.time())}}
        },
        upsert=True
    )

async def set_active_playlist(user_id: int, name: str):
    """sᴀᴠᴇ ʙᴜᴛᴛᴏɴ ᴋᴇ ʟɪʏᴇ ᴀᴄᴛɪᴠᴇ ᴘʟᴀʏʟɪsᴛ sᴇᴛ ᴋᴀʀᴇɪɴ"""
    await playlistdb.update_one({"user_id": user_id, "is_active": True}, {"$set": {"is_active": False}})
    await playlistdb.update_one({"user_id": user_id, "name": name.lower()}, {"$set": {"is_active": True}})

async def get_active_playlist(user_id: int):
    """ᴄᴜʀʀᴇɴᴛ ᴀᴄᴛɪᴠᴇ ᴘʟᴀʏʟɪsᴛ ᴋᴀ ɴᴀᴍᴇ"""
    active = await playlistdb.find_one({"user_id": user_id, "is_active": True})
    if active and "name" in active: return active["name"]
    first = await playlistdb.find_one({"user_id": user_id})
    return first["name"] if first and "name" in first else None

async def add_to_playlist(user_id: int, name: str, song_name: str, videoid: str):
    """ɢᴀᴀɴᴀ ᴘʟᴀʏʟɪsᴛ ᴍᴇɪɴ ᴀᴅᴅ ᴋᴀʀᴇɪɴ"""
    playlist = await get_playlist(user_id, name)
    if any(song["videoid"] == videoid for song in playlist):
        return False
    playlist.append({"title": song_name, "videoid": videoid})
    await save_playlist(user_id, name, playlist)
    return True
