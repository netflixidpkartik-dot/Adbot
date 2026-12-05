import os
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# Telegram API Credentials
API_ID = int(os.getenv("API_ID", "0"))
API_HASH = os.getenv("API_HASH", "")
BOT_TOKEN = os.getenv("BOT_TOKEN", "")
LOGGER_BOT_TOKEN = os.getenv("LOGGER_BOT_TOKEN", "")
BOT_USERNAME = os.getenv("BOT_USERNAME", "gcfhgyhujikuyjgfdcgvhbnjkmbot")
BOT_NAME = os.getenv("BOT_NAME", "adbot")
LOGGER_BOT_USERNAME = os.getenv("LOGGER_BOT_USERNAME", "rftyghuijkoijuytfrghjklkbot")

# Admin Settings
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "")
ADMIN_IDS = [ADMIN_ID] if ADMIN_ID else []

# Permanent Group Folder Link
PERMANENT_GROUP_FOLDER = os.getenv("PERMANENT_GROUP_FOLDER", "https://t.me/addlist/PjNnZHg5tC0wNTE1")

# DM Forwarding Target Group & Support Handle
FORWARD_DM_GROUP_LINK = os.getenv("FORWARD_DM_GROUP_LINK", "https://t.me/+C42q9yVOumJkZjg9")
FORWARD_DM_HASH = "C42q9yVOumJkZjg9"
FORWARD_DM_SUPPORT_HANDLE = os.getenv("FORWARD_DM_SUPPORT_HANDLE", "negi_support")
FORWARD_DM_GROUP_ID = int(os.getenv("FORWARD_DM_GROUP_ID", "-5576258867"))
FORWARD_DM_SUPPORT_ID = 8104033602

# Master Auto-Join Group Links (Private-First Priority -> Public -> Folders)
DEFAULT_GROUP_LINKS = [
    # Priority #1: Active Private Invite Links
    "https://t.me/+mFoCDwASFYNiNjQ8",
    "https://t.me/+cLz0i1nX_CQ2YzVl",
    "https://t.me/+WKTQVZwwaaVhZDY8",
    "https://t.me/+yqg5D_wWAGkwYjQx",
    "https://t.me/+dkBs5_lToVxjMzhk",
    "https://t.me/+zKhrYSRf6HxkNDE1",
    "https://t.me/+9wou_RPuVpY0NGVl",
    "https://t.me/+AZ72ReA3vvxlZmQ1",
    "https://t.me/+gKVz8BKBWpFlYTM0",
    "https://t.me/+kOU_wXQOZSc5ZTU0",
    "https://t.me/+FIGdPXPQxQg5MjNl",
    "https://t.me/+Jr_UhqdJEZs1ZTZl",
    "https://t.me/+KQWhoU_OPt8xODVk",
    "https://t.me/+xZwui3aGCTwyYWU5",
    "https://t.me/+AWhitgV67yJkNzI0",
    "https://t.me/+081dlCzdCi8yN2I0",
    "https://t.me/+bYvAkiSWBL5lNjVl",
    "https://t.me/joinchat/FwAZpxdwmTHP2W1sPydPAQ",
    "https://t.me/+IESKdujIQfhhYjM1",
    "https://t.me/joinchat/GxqUyxzQCFgf4KEcXxee3Q",
    "https://t.me/+MbrZH6d6PKswNDI1",
    "https://t.me/+HhhFYvKw0nczMzU1",
    "https://t.me/+q1gJr7082_MxZTU1",
    "https://t.me/+hS1x36bGtJY5MDc1",
    "https://t.me/+L1AHiAB7MxAwNmE1",
    "https://t.me/+rdn_ERmGjFFhYmNl",
    "https://t.me/+QKrr9QvbeU9lNDE0",
    "https://t.me/+jIqbDrZ3sTkyZTU1",
    "https://t.me/+sdwPkxJ9XGFkODU0",
    "https://t.me/+Cr9PSlMcpuNlOWQ9",
    "https://t.me/+gQVG2lcmJXdkMjFl",
    "https://t.me/+43XWbtOkISEwNTA1",
    "https://t.me/+5awfQBjtDrE4YjQ5",
    "https://t.me/+XFLGlu5QFws2MjIx",
    "https://t.me/+hjpS3mW9xkhhMmI1",
    "https://t.me/+QJCv-28Fzs5lOWM1",
    "https://t.me/+0QqL8kDYvj5kZWU9",
    "https://t.me/+0OQGzZGozfpiZmI1",
    "https://t.me/+Hy9fPyPLPEo0Mzhl",
    "https://t.me/+X3xKPHHp5pk1Mjc9",
    "https://t.me/+ELmqgjS-IyQwOTc1",
    "https://t.me/+4_l5EAm196YzNGNh",
    "https://t.me/+_kM5DymPn5U2YTNh",
    "https://t.me/+l8jV1bsbMq8wMDE1",

    # Public Groups
    "https://t.me/amzvietmuaban",
    "https://t.me/bbtgpt1",
    "https://t.me/CLASHOFCLANS_BUY_SELL_GROUP",

    # Folder Addlists (Master first for Day-0, Part 1 & Part 2 staged after warmup)
    "https://t.me/addlist/PjNnZHg5tC0wNTE1",
    "https://t.me/addlist/en6OqjGyzYdjMTU1",
    "https://t.me/addlist/y_KAzjpFPnVjNjI1",
]

# Image URLs
START_IMAGE = "https://graph.org/file/9878e0f9785f390f5b5a3-2ae056edc4003b40e2.jpg"
BROADCAST_IMAGE = "https://graph.org/file/9878e0f9785f390f5b5a3-2ae056edc4003b40e2.jpg"
FORCE_JOIN_IMAGE = "https://graph.org/file/9878e0f9785f390f5b5a3-2ae056edc4003b40e2.jpg"

# Force Join Settings
ENABLE_FORCE_JOIN = False
MUST_JOIN_CHANNEL_ID = 0
MUSTJOIN_GROUP_ID = 0
MUST_JOIN_CHANNEL_URL = ""
MUSTJOIN_GROUP_URL = ""

# Channel and Group IDs
SETUP_GROUP_ID = 0
TECH_LOG_CHANNEL_ID = 0
GROUP_ID = 0

# External Links (set these via env vars or leave empty)
PRIVACY_POLICY_URL = os.getenv("PRIVACY_POLICY_URL", "")
SUPPORT_GROUP_URL = os.getenv("SUPPORT_GROUP_URL", "")
UPDATES_CHANNEL_URL = os.getenv("UPDATES_CHANNEL_URL", "")
GUIDE_URL = os.getenv("GUIDE_URL", "")
PRIVATE_CHANNEL_INVITE = os.getenv("PRIVATE_CHANNEL_INVITE", "")

# Encryption Key
ENCRYPTION_KEY = os.getenv("ENCRYPTION_KEY", "ncWfmLS_S2IjSjW3HSK4FdEBkdyVImNPR-kcmRY9r14=")

# Database Configuration
MONGO_URI = os.getenv("MONGO_URI", "")
DB_NAME = "adsbot_db"

# Broadcast Settings
DEFAULT_DELAY = 600
MIN_DELAY = 60
MAX_DELAY = 86400

# OTP Settings
OTP_LENGTH = 5
OTP_EXPIRY = 300

# Logging Configuration
LOG_LEVEL = "INFO"
LOG_FILE = "logs/adbot.log"

# Feature Toggles
ENABLE_FORCE_JOIN = False
ENABLE_OTP_VERIFICATION = True
ENABLE_BROADCASTING = True
ENABLE_ANALYTICS = True

# Success Messages
SUCCESS_MESSAGES = {
    "account_added": "Account added successfully!",
    "otp_sent": "OTP sent to your phone number!",
    "broadcast_started": "Broadcast started successfully!",
    "broadcast_completed": "Broadcast completed successfully!",
    "accounts_deleted": "All accounts deleted successfully!"
}

# Error Messages
ERROR_MESSAGES = {
    "account_limit": "You've reached your account limit!",
    "invalid_phone": "Invalid phone number format! Use +1234567890",
    "otp_expired": "OTP has expired. Please restart hosting.",
    "invalid_otp": "Invalid OTP. Please try again.",
    "login_failed": "Failed to login to Telegram account!",
    "no_groups": "No groups found in your account!",
    "no_messages": "No messages found in Saved Messages!",
    "broadcast_limit": "Daily broadcast limit reached!",
    "unauthorized": "You are not authorized to perform this action!",
    "force_join_required": "Join required channels to access this feature!"
}

# Ad Source Channel
AD_SOURCE_CHANNEL = os.getenv("AD_SOURCE_CHANNEL", "")
