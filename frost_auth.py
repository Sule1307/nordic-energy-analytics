from pathlib import Path


def read_client_id():
    for line in Path(".env").read_text(encoding="utf-8-sig").splitlines():
        if line.startswith("FROST_CLIENT_ID="):
            return line.split("=", 1)[1].strip()
    raise RuntimeError("FROST_CLIENT_ID not found in .env")