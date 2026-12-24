"""Tests für src/config — Settings-Verhalten."""

import pytest

from src.config import Settings


class TestSettingsInstantiation:
    def test_missing_required_fields_raises(self, monkeypatch):
        """Ohne .env und ohne Env-Variablen: Pflichtfelder fehlen → ValidationError."""
        monkeypatch.delenv("DATABASE_URL", raising=False)
        monkeypatch.delenv("IMAP_HOST", raising=False)
        monkeypatch.delenv("IMAP_USER", raising=False)
        monkeypatch.delenv("IMAP_PASSWORD", raising=False)
        with pytest.raises(Exception):
            Settings(_env_file=None)

    def test_env_vars_are_picked_up(self, monkeypatch):
        monkeypatch.setenv("DATABASE_URL", "sqlite:///test.db")
        monkeypatch.setenv("IMAP_HOST", "imap.example.de")
        monkeypatch.setenv("IMAP_USER", "user@example.de")
        monkeypatch.setenv("IMAP_PASSWORD", "secret")
        monkeypatch.setenv("IMAP_PORT", "993")
        monkeypatch.setenv("IMAP_SSL", "true")
        s = Settings(_env_file=None)
        assert s.database_url == "sqlite:///test.db"
        assert s.imap_port == 993
        assert s.imap_ssl is True

    def test_defaults_for_optional_fields(self, monkeypatch):
        for var in (
            "DATABASE_URL",
            "IMAP_HOST",
            "IMAP_USER",
            "IMAP_PASSWORD",
            "IMAP_PORT",
            "IMAP_SSL",
        ):
            monkeypatch.delenv(var, raising=False)
        monkeypatch.setenv("DATABASE_URL", "sqlite:///test.db")
        monkeypatch.setenv("IMAP_HOST", "h")
        monkeypatch.setenv("IMAP_USER", "u")
        monkeypatch.setenv("IMAP_PASSWORD", "p")
        s = Settings(_env_file=None)
        assert s.imap_port == 143
        assert s.imap_ssl is False
        assert s.log_level == "INFO"
        assert s.llm_timeout == 120
