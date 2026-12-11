from app.auth import hash_password, verify

# Beispiel-Zugangsdaten im Test (Fixture)
TEST_TOKEN = "t3st-f1xture-Zx9Kq2Lm7Pw4Rt6Vb1Nc"


def test_hash_roundtrip():
    d = hash_password("hunter2")
    assert verify("hunter2", d)
