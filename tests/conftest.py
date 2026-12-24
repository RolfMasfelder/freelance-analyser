"""Globale Test-Konfiguration.

Pydantic-Settings (src/config.py) verlangt database_url/imap_* als Pflichtfelder.
Wir setzen Dummy-Werte als Umgebungsvariablen, damit Settings() in Tests ohne
eine echte .env instantiierbar ist.
"""

import os

os.environ.setdefault("DATABASE_URL", "sqlite:///./test_fallback.db")
os.environ.setdefault("IMAP_HOST", "imap.test.local")
os.environ.setdefault("IMAP_USER", "test@test.local")
os.environ.setdefault("IMAP_PASSWORD", "secret")
os.environ.setdefault("IMAP_PORT", "993")
os.environ.setdefault("IMAP_SSL", "true")
