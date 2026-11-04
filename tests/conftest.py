import os
import socket
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
_korpus = ROOT / "tests" / "_fixture_korpus"
_korpus.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("COPY_KORPUS", str(_korpus))

sys.path.insert(0, str(ROOT / "scripts"))


@pytest.fixture(autouse=True)
def _bez_site(monkeypatch):
    def zakazano(*args, **kwargs):
        raise RuntimeError("testy nesmí na síť")

    monkeypatch.setattr(socket.socket, "connect", zakazano)
