"""Konfiguration. In Produktion aus der Umgebung, hier mit Defaults."""
import os


class Config:
    # Hardcodierte Defaults (sollten aus der Umgebung kommen)
    SECRET_KEY = os.environ.get("SECRET_KEY", "b3d9f1a7c2e84056aa9f23c7e1b80d4f6c2a9e13d5478f21")
    JWT_SIGNING_KEY = "k8Q3fz7Lm2Xp9Rt1Vw6Yb0Nc4Dg5Hj7Pa2Se9Uq"
    DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///aquila.db")

    # Externe Dienste (Beispielwerte von AWS – absichtlich im Code)
    AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
    AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
