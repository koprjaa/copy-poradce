import json
from unittest.mock import patch

import stylo


def test_plain_strips_markdown_header_and_links():
    md = "# Titulek\nmeta\nurl\n\n**Ahoj** [odkaz](http://x.cz) svete."
    t = stylo.plain(md)
    assert "http" not in t
    assert "odkaz" in t
    assert "**" not in t


def test_features_without_udpipe_uses_mock_parse():
    fake_sents = [
        [("Ahoj", "ahoj", "INTJ", "Foreign=Yes"), ("!", ".", "PUNCT", "_")],
    ]

    with patch.object(stylo, "parse", return_value=fake_sents):
        f = stylo.features("# x\n\nAhoj!")
    assert f["slov"] >= 1
    assert "VERB" in f and "_lemmata" in f


def test_porovnej_delta(tmp_path):
    profil = {
        "rozsahy": {"VERB": {"p25": 0.0, "p75": 1.0}},
        "vocab": ["ahoj"],
        "mu": [0.5],
        "sd": [0.1],
    }
    pfile = tmp_path / "profil.json"
    pfile.write_text(json.dumps(profil), encoding="utf-8")
    text = tmp_path / "a.md"
    text.write_text("Ahoj svete.", encoding="utf-8")

    with patch.object(stylo, "parse", return_value=[[("a", "ahoj", "NOUN", "_")]]):
        res = stylo.porovnej(str(pfile), [str(text)])
    assert str(text) in res
    assert "delta_k_autorovi" in res[str(text)]
