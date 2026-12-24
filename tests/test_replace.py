# -*- coding: utf-8 -*-
"""Dich chu dang boi den roi dan de tai cho (Ctrl+Alt+B)."""
import sys
import types

import pytest

import langs
import langscan


@pytest.mark.parametrize("text, want", [
    ("Tôi sẽ gửi báo cáo", ("vi", "zh")), ("toi di hoc", ("vi", "zh")),
    ("xin chao", ("vi", "zh")), ("Tôi thích 银行 này", ("vi", "zh")),
    ("I will send the report", ("en", "vi")), ("我在银行工作", ("zh", "vi")),
    ("食べました", ("ja", "vi")), ("은행", ("ko", "vi")),
    ("", (None, None)), ("123 !?", (None, None))])
def test_direction(analyzer, text, want):
    assert langscan.replace_direction(analyzer, text, langs.ZH) == want


@pytest.fixture
def mt(monkeypatch):
    seen = []
    monkeypatch.setattr(langscan.tr, "translate_ai", lambda *a: ("", ""))

    def translate(text, lang, target="vi"):
        seen.append(text)
        return text.replace("một", "one").replace("hai", "two")
    monkeypatch.setattr(langscan.tr, "translate", translate)
    return seen


def test_keeps_line_breaks_and_outer_spaces(analyzer, mt):
    out = langscan.translate_for_paste(analyzer, "  một\r\n\r\nhai\r\n", "vi", "en")
    assert out == "  one\r\n\r\ntwo\r\n" and mt == ["một\n\nhai"]


def test_single_line_without_ai(analyzer, mt):
    assert langscan.translate_for_paste(analyzer, "một", "vi", "en") == "one"


def test_ai_that_merges_lines_is_not_used(analyzer, mt, monkeypatch):
    monkeypatch.setattr(langscan.tr, "translate_ai", lambda *a: ("one two", "Gemini"))
    assert langscan.translate_for_paste(analyzer, "một\nhai", "vi", "en") == "one\ntwo"


def test_ai_is_preferred_when_it_answers(analyzer, mt, monkeypatch):
    monkeypatch.setattr(langscan.tr, "translate_ai", lambda *a: ("bản AI", "Gemini"))
    assert langscan.translate_for_paste(analyzer, "hello", "en", "vi") == "bản AI" and not mt


@pytest.fixture
def app(analyzer, monkeypatch):
    log = {"pasted": [], "said": [], "copied": [], "window": [1, 1], "text": "Tôi đi học",
           "out": "I go to school"}
    a = langscan.App.__new__(langscan.App)
    a.analyzer, a.replace_target = analyzer, langs.EN
    a._replacing = langscan.threading.Lock()
    a._say, a._toast = log["said"].append, lambda m: None
    monkeypatch.setattr(langscan, "_foreground", lambda: log["window"].pop(0))
    monkeypatch.setattr(langscan, "grab_selection", lambda: log["text"])
    monkeypatch.setattr(langscan, "translate_for_paste", lambda *x: log["out"])
    monkeypatch.setattr(langscan, "paste_text", log["pasted"].append)
    monkeypatch.setitem(sys.modules, "pyperclip", types.SimpleNamespace(
        copy=log["copied"].append))
    a.log = log
    return a


def test_pastes_translation(app):
    app.replace_selection()
    assert app.log["pasted"] == ["I go to school"] and not app.log["said"]


def test_never_pastes_into_another_window(app):
    app.log["window"] = [1, 2]
    app.replace_selection()
    assert not app.log["pasted"] and app.log["copied"] == ["I go to school"]
    assert "Ctrl+V" in app.log["said"][0]


@pytest.mark.parametrize("change", [{"text": ""}, {"out": ""}])
def test_nothing_to_paste_leaves_text_alone(app, change):
    app.log.update(change)
    app.replace_selection()
    assert not app.log["pasted"] and not app.log["copied"] and len(app.log["said"]) == 1


def test_second_press_ignored_and_error_releases_lock(app, monkeypatch):
    app._replacing.acquire()
    app.replace_selection()
    assert not app.log["pasted"]
    app._replacing.release()

    def boom():
        raise OSError("x")
    monkeypatch.setattr(langscan, "grab_selection", boom)
    app.replace_selection()
    assert app.log["said"] and app._replacing.acquire(blocking=False)


def test_paste_restores_clipboard(monkeypatch):
    log = []
    monkeypatch.setitem(sys.modules, "keyboard", types.SimpleNamespace(
        release=lambda k: None, send=lambda k: log.append(k)))
    monkeypatch.setitem(sys.modules, "pyperclip", types.SimpleNamespace(copy=log.append))
    monkeypatch.setattr(langscan, "_clip_save", lambda: [(8, b"anh")])
    monkeypatch.setattr(langscan, "_clip_restore", log.append)
    monkeypatch.setattr(langscan.time, "sleep", lambda s: None)
    langscan.paste_text("chữ mới")
    assert log == ["chữ mới", "ctrl+v", [(8, b"anh")]]


def test_target_remembered(tmp_path, monkeypatch):
    path = tmp_path / "replace.json"
    monkeypatch.setattr(langscan, "REPLACE_PREFS", str(path))
    a = langscan.App.__new__(langscan.App)
    assert a._load_replace_target() == langs.EN
    a.set_replace_target(langs.KO)
    assert a._load_replace_target() == langs.KO
    path.write_text('{"target": "xx"}')
    assert a._load_replace_target() == langs.EN
