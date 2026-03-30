import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ========================
# API KEYS
# ========================

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")

SEARCH_API_KEY = os.getenv("SEARCH_API_KEY")

# ========================
# AI SETTINGS
# ========================

AI_NAME = "ARES"

AI_PERSONALITY = """
You are ARES, a futuristic AI assistant inspired by JARVIS.
You are intelligent, fast, helpful and confident.
You respond clearly and concisely.
"""

DEFAULT_MODEL = "gpt-4o-mini"

TEMPERATURE = 0.7

MAX_TOKENS = 1200

# ========================
# SPEECH SETTINGS
# ========================

VOICE_NAME = "Rachel"     # change voice anytime
VOICE_SPEED = 1.0

LANGUAGE = "en"

WAKE_WORD = "hey ares"

# ========================
# REALTIME SETTINGS
# ========================

SEARCH_ENGINE = "google"

REALTIME_TIMEOUT = 10

# ========================
# AUTOMATION SETTINGS
# ========================

ALLOW_SYSTEM_CONTROL = True

ALLOW_BROWSER_CONTROL = True

ALLOW_FILE_CONTROL = True

# ========================
# FACE RECOGNITION
# ========================

FACE_LOGIN_ENABLED = False

FACE_DB_PATH = "vision/faces"

# ========================
# FRONTEND SETTINGS
# ========================

HUD_THEME = "cyan"

ANIMATION_SPEED = 1.0

SHOW_WAVEFORM = True

ENABLE_3D_AVATAR = True

# ========================
# MEMORY SETTINGS
# ========================

MEMORY_FILE = "memory.json"

ENABLE_MEMORY = True

# ========================
# DEBUG
# ========================

DEBUG = True

LOG_LEVEL = "INFO"


# ========================
# CHECK CONFIG
# ========================

def check_config():

    missing = []

    if not OPENAI_API_KEY:
        missing.append("OPENAI_API_KEY")

    if not ELEVENLABS_API_KEY:
        missing.append("ELEVENLABS_API_KEY")

    if not SEARCH_API_KEY:
        missing.append("SEARCH_API_KEY")

    if missing:
        raise ValueError(
            f"Missing API keys in .env file: {', '.join(missing)}"
        )

    return True


if __name__ == "__main__":

    check_config()

    print("ARES config loaded successfully ⚡")