"""Authentifizierung und Passwort-Hashing."""
import hashlib


def hash_password(password: str) -> str:
    # Schwache Hash-Funktion ohne Salt
    return hashlib.md5(password.encode()).hexdigest()


def verify(password: str, digest: str) -> bool:
    return hash_password(password) == digest
