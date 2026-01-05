import html
import re
from datetime import datetime
from pyrogram.types import Message, User
from DestinyxMusic import app
from DestinyxMusic.core.mongo import users_collection, sudoers_collection, groups_collection
from config import OWNER_ID, LOGGER_ID, BOT_NAME

# --- 👑 SUDO SYSTEM ---
# Music Bot ke filters.user() ke sath sync rahega
SUDO_USERS = set()

async def reload_sudoers():
    """Sudo users ko database aur config se load karta hai."""
    SUDO_USERS.clear()
    SUDO_USERS.add(OWNER_ID)
    # Database se sudo fetch karna (Async logic)
    async for doc in sudoers_collection.find({}):
        SUDO_USERS.add(doc["user_id"])

# --- 👤 MENTION SYSTEM (Pyrogram Compatible) ---
def get_mention(user, custom_name=None):
    """Clickable HTML link for Pyrogram Users."""
    if not user:
        return "Unknown"
    uid = user.id
    name = user.first_name or "User"
    safe_name = html.escape(custom_name or name)
    return f'<a href="tg://user?id={uid}"><b>{safe_name}</b></a>'

# --- 🌟 LOGGING SYSTEM ---
async def log_to_channel(event_type: str, details: dict):
    """Music bot ke Logger ID par economy events bhejne ke liye."""
    if not LOGGER_ID:
        return
    now = datetime.now().strftime("%I:%M:%S %p")
    text = f"📜 <b>{event_type.upper()}</b>\n"
    text += "━━━━━━━━━━━━━━━━━━\n"
    for k, v in details.items():
        text += f"<b>{k.title()}:</b> {v}\n"
    text += "━━━━━━━━━━━━━━━━━━\n"
    text += f"⌚ <code>{now}</code>"
    try:
        await app.send_message(LOGGER_ID, text)
    except:
        pass

# --- 🛡️ PROTECTION ENGINE ---
def is_protected(user_data):
    """Check if user has active protection."""
    if not user_data:
        return False
    now = datetime.utcnow()
    expiry = user_data.get("protection_expiry")
    return expiry and expiry > now

# --- 💰 ECONOMY UTILS ---
def format_money(amount): 
    return f"${amount:,}"

async def ensure_user_exists(user: User):
    """Music bot ke Async Mongo ke sath user sync."""
    if not user:
        return None
    user_id = user.id
    un = user.username.lower() if user.username else None
    
    user_doc = await users_collection.find_one({"user_id": user_id})
    if not user_doc:
        new_user = {
            "user_id": user_id, 
            "name": user.first_name, 
            "username": un,
            "balance": 500, 
            "status": "alive", 
            "kills": 0, 
            "daily_kills": 0, 
            "daily_robs": 0
        }
        await users_collection.insert_one(new_user)
        return new_user
    return user_doc

async def resolve_target(message: Message):
    """Pyrogram target resolver (Reply or Mention/ID)."""
    if message.reply_to_message:
        target_user = message.reply_to_message.from_user
        return await ensure_user_exists(target_user), None
    
    args = message.text.split()
    if len(args) < 2:
        return None, "ᴛᴀʀɢᴇᴛ ɴᴏᴛ ғᴏᴜɴᴅ."
    
    query = args[1]
    if query.isdigit():
        doc = await users_collection.find_one({"user_id": int(query)})
    else:
        clean_un = query.replace("@", "").lower()
        doc = await users_collection.find_one({"username": clean_un})
    
    if not doc:
        return None, "ᴜsᴇʀ ɴᴏᴛ ғᴏᴜɴᴅ ɪɴ ᴅᴀᴛᴀʙᴀsᴇ."
    return doc, None
