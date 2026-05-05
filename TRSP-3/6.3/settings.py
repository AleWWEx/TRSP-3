import os

from dotenv import load_dotenv

load_dotenv()

MODE = os.getenv("MODE", "DEV").upper()
if MODE not in {"DEV", "PROD"}:
    raise RuntimeError("MODE must be either DEV or PROD")

DOCS_USER = os.getenv("DOCS_USER", "docsadmin")
DOCS_PASSWORD = os.getenv("DOCS_PASSWORD", "docssecret")
