"""Krypto-Helfer (Token-Signatur, Schlüsselerzeugung)."""
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes


def new_rsa_keypair():
    # Quantenanfälliges Verfahren (RSA)
    return rsa.generate_private_key(public_exponent=65537, key_size=2048)


def sign(private_key, message: bytes) -> bytes:
    return private_key.sign(message, padding.PKCS1v15(), hashes.SHA256())
