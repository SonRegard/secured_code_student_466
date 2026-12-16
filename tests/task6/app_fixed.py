import os
import tempfile


def write_if_safe(path, content):
    """Създава НОВ файл; ако пътят съществува -> FileExistsError."""
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, 'w', encoding='utf-8') as f:
        f.write(content)


def overwrite_atomic(path, content):
    """Разширение: презаписване чрез временен файл + атомично rename."""
    folder = os.path.dirname(os.path.abspath(path))
    fd, tmp = tempfile.mkstemp(dir=folder)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            f.write(content)
        os.replace(tmp, path)  # сменя името, не пише в стария файл
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
