import glob
import os
import re
import subprocess

ALLOWED_EXT = ('.txt', '.log', '.csv', '.md')
SAFE_NAME = re.compile(r'[\w.\-*?]+')  # без интервали, пътища и ; & |
SAFE_OUT = re.compile(r'[\w.\-]+\.tar\.gz')


def compress(pattern, out='out.tar.gz'):
    if not SAFE_NAME.fullmatch(pattern) or not pattern.lower().endswith(ALLOWED_EXT):
        raise ValueError('Непозволен шаблон')
    if not SAFE_OUT.fullmatch(out):
        raise ValueError('Непозволено име на архив')
    # без shell няма кой да разгъне *, затова го правим тук
    files = [f for f in glob.glob(pattern) if os.path.isfile(f)]
    if not files:
        raise ValueError('Няма съвпадащи файлове')
    # '--' спира файл с име като '-x.txt' да се приеме за опция
    return subprocess.run(['tar', '-czf', out, '--', *files]).returncode
