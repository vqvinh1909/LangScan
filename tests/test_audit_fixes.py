# -*- coding: utf-8 -*-
"""Cac loi tim thay trong dot audit 2026-12-24 - moi loi mot test."""
import io
import lzma
import os
import tarfile
import threading
import time

import pytest

import autostart
import caidat_tiengnhat
import japanese
import korean
import langs
import langscan
import offline_mt
import reverse
import translate


# ---- chu co dau khong phai luc nao cung la tieng Viet
@pytest.mark.parametrize("text, lang, is_vi", [
    ("I met her at a café", langs.EN, False),
    ("Pokémon", langs.EN, False),
    ("The fiancé sent his résumé yesterday", langs.EN, False),
    ("résumé", langs.EN, False),
    ("yín háng", langs.ZH, False),
    ("nǐ hǎo", langs.ZH, False),
    ("wǒ shì xuéshēng", langs.ZH, False),
    ("ngân hàng", None, True),
    ("cà phê", None, True),
    ("gì", None, True),
    ("hoà bình", None, True),
    ("quán café mới mở", None, True),
    ("Cài Windows", None, True),
])
def test_accented_text_routing(analyzer, text, lang, is_vi):
    r = langscan.route_text(analyzer, text, None, "auto")
    assert (r[0], r[5]) == (lang, is_vi)


def test_marked_pinyin_is_looked_up_as_pinyin(analyzer):
    lang, cards = langscan.route_text(analyzer, "yín háng", None, "auto")[:2]
    assert langscan.wants_phonetic("yín háng", False, "auto", lang, cards)[0]
    assert "银行" in [c.word for c in reverse.Reverse(analyzer).search_pinyin("yín háng")]


def test_accented_english_word_is_one_card(analyzer):
    cards = analyzer.analyze("at a café")[1]
    assert [c.word for c in cards] == ["café"] and cards[0].found


# ---- khoi dong cung Windows
def test_autostart_task_survives_battery_and_three_days(monkeypatch):
    ran = []

    def run(args):
        ran.append(" ".join(args))
        return type("R", (), {"returncode": 0, "stdout": "", "stderr": ""})()
    monkeypatch.setattr(autostart, "_run", run)
    monkeypatch.setattr(autostart, "is_admin", lambda: True)
    assert autostart.install()
    assert "/Create" in ran[-2]
    for part in ("'LangScan'", "-AllowStartIfOnBatteries", "-DontStopIfGoingOnBatteries",
                 "-ExecutionTimeLimit ([TimeSpan]::Zero)"):
        assert part in ran[-1]


# ---- cai tu dien Nhat
def _tar(path, xz):
    with tarfile.open(path, "w:gz") as tar:
        info = tarfile.TarInfo("x/jamdict.db.xz")
        info.size = len(xz)
        tar.addfile(info, io.BytesIO(xz))


def test_interrupted_extract_leaves_no_database(tmp_path, monkeypatch):
    db = tmp_path / "jamdict.db"
    monkeypatch.setattr(caidat_tiengnhat, "DB_PATH", str(db))
    data = os.urandom(300000)
    xz = lzma.compress(data)
    _tar(str(tmp_path / "bad.tar.gz"), xz[:len(xz) // 2])
    with pytest.raises(EOFError):
        caidat_tiengnhat.extract_db(str(tmp_path / "bad.tar.gz"))
    assert not db.exists() and not (tmp_path / "jamdict.db.part").exists()
    _tar(str(tmp_path / "good.tar.gz"), xz)
    caidat_tiengnhat.extract_db(str(tmp_path / "good.tar.gz"))
    assert db.read_bytes() == data


# ---- dich offline
def test_offline_download_needs_runtime_first(monkeypatch):
    monkeypatch.setattr(offline_mt, "runtime_ready", lambda: False)
    monkeypatch.setattr(offline_mt, "_index", lambda: pytest.fail("khong duoc tai"))
    assert "requirements.txt" in offline_mt.download()[1]


# ---- Bing
def _translate_25(monkeypatch, fetch):
    monkeypatch.setattr(translate, "_bing_state", {})
    monkeypatch.setattr(translate, "_bing_fetch", fetch)
    errors = []

    def one(i):
        try:
            translate._bing("w%d" % i, "ja")
        except Exception as e:
            errors.append(e)
    threads = [threading.Thread(target=one, args=(i,)) for i in range(25)]
    [t.start() for t in threads]
    [t.join() for t in threads]
    return errors


def test_bing_page_loaded_once_for_many_cards(monkeypatch):
    loads = []

    class Opener(object):
        def open(self, url, body, timeout=0):
            return io.BytesIO(b'[{"translations": [{"text": "x"}]}]')

    def fetch():
        loads.append(1)
        time.sleep(0.05)
        return {"opener": Opener(), "key": "1", "token": "t", "url": "u"}
    assert _translate_25(monkeypatch, fetch) == [] and len(loads) == 1


def test_bing_down_is_not_retried_by_every_card(monkeypatch):
    loads = []

    def fetch():
        loads.append(1)
        time.sleep(0.05)
        raise OSError("bi chan")
    assert len(_translate_25(monkeypatch, fetch)) == 25 and len(loads) == 1


@pytest.mark.parametrize("text", ["A short sentence here. " * 200,
                                  "Ngan. " + "tu " * 900, "x" * 2500])
def test_long_text_parts_fit_bing(text):
    parts = translate._split_long(text.strip())
    assert all(len(p) <= translate.BING_MAX for p in parts)
    assert "".join("".join(parts).split()) == "".join(text.split())      # khong mat chu


# ---- phien am
@pytest.mark.parametrize("kana, want", [
    ("ファイル", "fairu"), ("パーティー", "paatii"), ("ヴァイオリン", "vaiorin"),
    ("チェック", "chekku"), ("フォーク", "fooku"), ("ウィンドウ", "windou"),
    ("コーヒー", "koohii"), ("きゃく", "kyaku"), ("がっこう", "gakkou"),
])
def test_loanword_romaji(kana, want):
    assert japanese.to_romaji(kana) == want


@pytest.mark.parametrize("word, want", [
    ("좋아요", "joayo"), ("괜찮아요", "gwaenchanayo"), ("싫어요", "sireoyo"),
    ("연락", "yeollak"), ("빨리", "ppalli"), ("설날", "seollal"),
    ("좋다", "jota"), ("많고", "manko"), ("싫다", "silta"), ("좋지", "jochi"),
    ("같이", "gachi"), ("굳이", "guji"), ("같아요", "gatayo"), ("한국어", "hangugeo"),
])
def test_korean_sound_changes(word, want):
    assert korean.romanize(word) == want


# ---- ep thuat ngu
def test_more_than_ten_terms_do_not_mix(analyzer, monkeypatch):
    terms = ["term" + c for c in "abcdefghijklm"]
    monkeypatch.setattr(analyzer, "_glossary_hits", lambda *a: [
        ("big " + t, ["nghĩa-" + t], "it") for t in terms])
    text = ", ".join("big " + t for t in terms)
    out = analyzer.enforce_terms(text, "en", "sai het", "vi", lambda s: s)
    assert out == ", ".join("nghĩa-" + t for t in terms)
    # ZQ1 bi mat nhung ZQ10 con: giu ban cu, khong nham la con du
    assert analyzer.enforce_terms(text, "en", "sai het", "vi",
                                  lambda s: s.replace("ZQ1,", ",")) == "sai het"


def test_code_names_keep_their_dots(analyzer):
    assert analyzer.prepare_for_mt("Use System.IO and Node.JS here.Then I stop.I am done", "en") \
        == "Use System.IO and Node.JS here. Then I stop. I am done"


# ---- tu la chi goi dich may, khong goi them AI
def test_only_whole_sentence_uses_ai():
    import inspect
    assert "ai=True" not in inspect.getsource(langscan.Popup._card_block)
    assert "ai=True" in inspect.getsource(langscan.Popup._phrase_line)


# ---- chi muc tra nguoc
def test_reverse_cache_expires_when_any_source_changes(tmp_path):
    cache, a, b = (str(tmp_path / n) for n in ("c.pickle", "a.tsv", "b.tsv"))
    for p in (a, b):
        open(p, "w").close()
        os.utime(p, (1000, 1000))
    reverse.Reverse._save_cache(cache, ["x"])
    assert reverse.Reverse._load_cache(cache, a, b) == ["x"]
    later = time.time() + 100
    os.utime(b, (later, later))
    assert reverse.Reverse._load_cache(cache, a, b) is None
