"""Application configuration loaded from environment variables."""

import os
from dotenv import load_dotenv

load_dotenv()

USER_ID: str = os.getenv("USER_ID", "sarvagyasharma_ddmmyyyy")
EMAIL: str = os.getenv("EMAIL", "REPLACE_ME")
ROLL_NUMBER: str = os.getenv("ROLL_NUMBER", "REPLACE_ME")
