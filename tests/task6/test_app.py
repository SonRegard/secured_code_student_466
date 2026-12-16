import os

import pytest

import app
import app_fixed


@pytest.fixture
def files(tmp_path):
    victim = tmp_path / 'victim.txt'
    victim.write_text('original')
    return tmp_path, tmp_path / 'target.txt', victim


def swap(tmp_path, target, victim):
    """Атаката: target става hardlink към файла-свидетел."""
    link = tmp_path / 'link'
    os.link(victim, link)
    os.replace(link, target)


def test_vulnerable_writes_into_victim(files, monkeypatch):
    tmp_path, target, victim = files

    def check_then_swap(path):
        swap(tmp_path, target, victim)  # точно след проверката
        return False

    monkeypatch.setattr(app.os.path, 'islink', check_then_swap)
    app.write_if_safe(target, 'secret')
    assert victim.read_text() == 'secret'


def test_fixed_fails_closed(files, monkeypatch):
    tmp_path, target, victim = files
    real_open = os.open

    def swap_then_open(*args, **kwargs):
        swap(tmp_path, target, victim)  # в последния възможен момент
        return real_open(*args, **kwargs)

    monkeypatch.setattr(app_fixed.os, 'open', swap_then_open)
    with pytest.raises(FileExistsError):
        app_fixed.write_if_safe(target, 'secret')
    assert victim.read_text() == 'original'


def test_fixed_creates_new_file(files):
    _, target, _ = files
    app_fixed.write_if_safe(target, 'secret')
    assert target.read_text() == 'secret'


def test_atomic_overwrite_keeps_victim(files):
    tmp_path, target, victim = files
    swap(tmp_path, target, victim)
    app_fixed.overwrite_atomic(target, 'secret')
    assert target.read_text() == 'secret'
    assert victim.read_text() == 'original'
