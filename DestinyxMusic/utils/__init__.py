from .channelplay import *
from .database import *
from .decorators import *
from .extraction import *
from .formatters import *
from .inline import *
from .pastebin import *
from .sys import *

# --- 💰 BAKA ECONOMY HELPERS ---
# Ye functions Ryan.py ke crash ko rokne ke liye zaroori hain

def get_mention(name, user_id):
    """Creates a clickable mention for users."""
    return f"[{name}](tg://user?id={user_id})"

# Note: ensure_user_exists ab seedha 'from .database import *' se aa jayega 
# kyunki humne use database.py mein add kar diya hai.
