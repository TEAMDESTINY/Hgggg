# Copyright (c) 2026 Telegram:- @WTF_Phantom <DevixOP>
# FINAL MASTER RYAN.PY - SYNCED WITH DESTINYXMUSIC CORE

import os
import logging
import sys

# --- 🛠️ PATH SETUP (Sabse Pehle) ---
# Root folder aur modules path ko prioritize kar rahe hain
root_path = os.getcwd()
sys.path.insert(0, root_path) 
sys.path.insert(0, os.path.join(root_path, "DestinyxMusic"))
sys.path.insert(0, os.path.join(root_path, "DestinyxMusic", "plugins", "Destiny"))

from telegram.ext import (
    ApplicationBuilder, CommandHandler, CallbackQueryHandler, 
    MessageHandler, ChatMemberHandler, filters
)
from telegram.request import HTTPXRequest

# --- LOGGING ---
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

# --- INTERNAL IMPORTS ---
try:
    # Seedha config import karo
    import config
    
    # Token check: BOT_TOKEN ya TOKEN dono support karega
    TOKEN = getattr(config, "BOT_TOKEN", getattr(config, "TOKEN", None))
    
    # Direct modules import (plugins/Destiny folder se)
    import start, economy, game, admin, broadcast, fun, events, ping, chatbot, riddle, waifu, shop, couple, bomb, welcome, utils
    
    BOT_NAME = getattr(utils, "BOT_NAME", "Baka")
    
except ImportError as e:
    # Error aane par exact path dikhayega taaki debug ho sake
    print(f"❌ Critical Import Error: {e}")
    print(f"💡 Python looked in: {sys.path[:3]}")
    exit(1)

# --- 🌹 STYLIZED STARTUP MENU ---
async def post_init(application):
    """Bot menu mein stylized commands sync karta hai"""
    commands = [
        ("start", "🌹 𝚂𝚝𝚊𝚛𝚝 𝙼𝚊𝚒ന് 𝙼𝚎ന്𝚞"), ("help", "🌹 𝙷𝚎𝚕𝚙 𝙶𝚞𝚒𝚍𝚎 𝙳𝚒𝚊𝚛𝚢"),
        ("bal", "🌹 𝚆𝚊ʟʟᴇᴛ 𝙱ᴀʟᴀന്𝚌𝚎"), ("toprich", "🌹 𝚁𝚒𝚌𝚑 𝙻𝚎𝙰𝚍𝚎𝚛𝚋𝚘𝚊rd"), 
        ("topkill", "🌹 𝙺𝚒𝚕𝚕 𝙻𝚎𝙰𝚍𝚎rboard"), ("daily", "🌹 𝙲𝚕𝚊𝚒𝚖 $𝟷𝟶𝟶𝟶 (𝙳𝚖 𝙾ന്ly)"),
        ("bomb", "🌹 𝚂𝚝𝚊𝚛𝚝 𝙱𝚘𝚖𝚋 𝙶ᴀ𝚖𝚎"), ("leaders", "🌹 𝙱𝚘𝚖𝚋 𝙶ᴀ𝚖𝚎 𝚁ᴀന്𝚔𝚒ന്𝚐𝚜"),
        ("claim", "🌹 𝙶𝚛𝚘𝚞𝚙 𝚁ᴇ𝚠ᴀрд 𝙲𝚕𝚊𝚒𝚖"), ("kill", "🌹 𝙺𝚒𝚕𝚕 𝚂𝚘𝚖𝚎𝚘ന്ne"), 
        ("rob", "🌹 𝚂𝚝ᴇᴀʟ 𝙼𝚘ന്ey (𝙻𝚒ਮ𝚒𝚝)"), ("items", "🌹 𝙶𝚒𝚏𝚝 𝚂𝚑𝚘𝚙 𝙸𝚝𝚎𝚖𝚜"),
        ("item", "🌹 𝙼𝚢 𝙸ന്分Inventory"), ("myrank", "🌹 𝙶ʟᴏʙᴀʟ 𝚁ᴀന്𝚔 𝚂ᴛᴀᴛ𝚜"),
        ("economy", "🌹 𝙴𝚌𝚘ന്𝚘𝚖𝚢 𝙶𝚞𝚒𝚍𝚎 𝙱𝚘𝚘𝚔")
    ]
    await application.bot.set_my_commands(commands)
    print(f"✅ {BOT_NAME} Rose-Styled Menu Synchronized!")

# --- MAIN ENGINE ---
if __name__ == '__main__':
    if not TOKEN:
        print("CRITICAL: BOT_TOKEN MISSING IN CONFIG.PY!")
    else:
        # High traffic handling optimized connection
        t_request = HTTPXRequest(connection_pool_size=30, read_timeout=40.0)
        app_bot = ApplicationBuilder().token(TOKEN).request(t_request).post_init(post_init).build()

        # --- 🌹 Core Registration ---
        app_bot.add_handler(CommandHandler("start", start.start))
        app_bot.add_handler(CommandHandler("help", start.help_command))
        app_bot.add_handler(CommandHandler("welcome", welcome.welcome_command))
        app_bot.add_handler(CallbackQueryHandler(start.help_callback, pattern="^help_|return_start"))
        app_bot.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome.new_member))
        
        # --- 🔐 Admin & Sudo ---
        app_bot.add_handler(CommandHandler("sudo", admin.sudo_help))
        app_bot.add_handler(CommandHandler("addcoins", admin.addcoins))
        app_bot.add_handler(CommandHandler("rmcoins", admin.rmcoins))
        app_bot.add_handler(CommandHandler("freerevive", admin.freerevive))
        app_bot.add_handler(CommandHandler("unprotect", admin.unprotect))
        app_bot.add_handler(CommandHandler("broadcast", broadcast.broadcast))
        app_bot.add_handler(CommandHandler("bombcancel", bomb.bomb_cancel)) 
        app_bot.add_handler(CallbackQueryHandler(admin.confirm_handler, pattern=r"^cnf\|"))
        
        # --- 💰 Economy ---
        app_bot.add_handler(CommandHandler("bal", economy.balance))
        app_bot.add_handler(CommandHandler("daily", economy.daily_bonus)) 
        app_bot.add_handler(CommandHandler("toprich", economy.toprich))   
        app_bot.add_handler(CommandHandler("myrank", economy.my_rank))    
        app_bot.add_handler(CommandHandler("give", economy.give))
        app_bot.add_handler(CommandHandler("topkill", economy.top_kill))
        
        # --- 🛒 Shop ---
        app_bot.add_handler(CommandHandler("items", shop.items_list))   
        app_bot.add_handler(CommandHandler("item", shop.view_inventory)) 
        app_bot.add_handler(CommandHandler("gift", shop.gift_item))      
        
        # --- ⚔️ Combat ---
        app_bot.add_handler(CommandHandler("kill", game.kill))
        app_bot.add_handler(CommandHandler("rob", game.rob)) 
        app_bot.add_handler(CommandHandler("revive", game.revive))
        app_bot.add_handler(CommandHandler("protect", game.protect))
        
        # --- 💣 Bomb Game ---
        app_bot.add_handler(CommandHandler("bomb", bomb.start_bomb))
        app_bot.add_handler(CommandHandler("join", bomb.join_bomb))
        app_bot.add_handler(CommandHandler("pass", bomb.pass_bomb))
        app_bot.add_handler(CommandHandler("leaders", bomb.bomb_leaders)) 
        app_bot.add_handler(CommandHandler("bombrank", bomb.bomb_myrank)) 
        
        # --- 🧠 AI & Fun ---
        app_bot.add_handler(CommandHandler("ask", chatbot.ask_ai))
        app_bot.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), chatbot.ai_message_handler))
        app_bot.add_handler(CommandHandler("couple", couple.couple)) 
        app_bot.add_handler(CommandHandler("waifu", waifu.waifu_cmd)) 
        app_bot.add_handler(CommandHandler("riddle", riddle.riddle))
        app_bot.add_handler(CommandHandler("dice", fun.dice))
        app_bot.add_handler(CommandHandler("slots", fun.slots))
        
        # --- 📊 Logs & Events ---
        app_bot.add_handler(CommandHandler("claim", events.claim_group))
        app_bot.add_handler(CommandHandler("ping", ping.ping))
        app_bot.add_handler(MessageHandler(filters.ChatType.GROUPS, events.group_tracker), group=3)
        app_bot.add_handler(ChatMemberHandler(events.chat_member_update, ChatMemberHandler.MY_CHAT_MEMBER))

        print(f"🚀 {BOT_NAME} MASTER ENGINE ONLINE!")
        app_bot.run_polling(drop_pending_updates=True)
