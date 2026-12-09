"""Příkazy v SKILL.md musí jít spustit tak, jak je skill nainstalovaný podle README."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_skill_commands_use_readme_install_path_and_corpus_env():
    install = re.search(r"git clone \S+ (\S+)", (ROOT / "README.md").read_text(encoding="utf-8")).group(1)
    prikazy = [
        radek
        for radek in (ROOT / "SKILL.md").read_text(encoding="utf-8").splitlines()
        if "scripts/" in radek and "python3" in radek
    ]
    assert prikazy
    for radek in prikazy:
        for cesta in re.findall(r"(\S+)/scripts/(\S+)", radek):
            assert cesta[0] == install, radek
            assert (ROOT / "scripts" / cesta[1]).exists(), radek
        if "prekryv.py" in radek:
            assert "COPY_KORPUS=" in radek, radek
