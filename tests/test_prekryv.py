"""prekryv.py je skript s module-level CLI — testujeme přes subprocess, ne import."""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "prekryv.py"


def test_prekryv_reports_shared_ngrams(tmp_path):
    (tmp_path / "01-korpus.md").write_text(
        "alpha beta gamma delta epsilon zeta eta theta", encoding="utf-8"
    )
    vystup = tmp_path / "vystup.md"
    vystup.write_text(
        "alpha beta gamma delta epsilon zeta eta theta iota", encoding="utf-8"
    )
    env = {**os.environ, "COPY_KORPUS": str(tmp_path)}
    r = subprocess.run(
        [sys.executable, str(SCRIPT), str(vystup)],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    assert r.returncode == 0
    assert "sdílených" in r.stdout
    assert "CELKEM" in r.stdout


def test_prekryv_fails_when_corpus_is_missing(tmp_path):
    # Překlep v COPY_KORPUS dřív tiše vrátil "CELKEM 0", tedy falešné "žádná shoda s korpusem".
    vystup = tmp_path / "vystup.md"
    vystup.write_text("alpha beta gamma delta epsilon zeta eta theta", encoding="utf-8")
    env = {**os.environ, "COPY_KORPUS": str(tmp_path / "neexistuje")}
    r = subprocess.run(
        [sys.executable, str(SCRIPT), str(vystup)],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    assert r.returncode != 0
    assert "CELKEM" not in r.stdout
