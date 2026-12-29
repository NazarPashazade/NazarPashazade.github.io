"""Raises kaldrix-update/minimum.json to the version each store hands out now. It never lowers a number."""

import json
import re
import sys
import time
import urllib.request
from pathlib import Path

FILE = Path(sys.argv[1] if len(sys.argv) > 1 else "kaldrix-update/minimum.json")
APPLE = "https://itunes.apple.com/lookup?bundleId=com.kaldrix.game"
GOOGLE = "https://play.google.com/store/apps/details?id=com.ironwarrant.game&hl=en&gl=US"


def read(url):
    for wait in (5, 15, None):
        try:
            # Apple serves an old cached answer without a changing parameter.
            with urllib.request.urlopen(f"{url}&t={int(time.time())}", timeout=30) as response:
                return response.read().decode()
        except OSError:
            if wait is None:
                raise
            time.sleep(wait)


def ios():
    return json.loads(read(APPLE))["results"][0]["version"]


def android():
    return re.search(r'\[\[\["(\d+\.\d+\.\d+)"\]\]', read(GOOGLE))[1]


def number(version):
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError(f"not a version: {version!r}")
    return tuple(map(int, version.split(".")))


minimum, failed = json.loads(FILE.read_text()), False
for name, store in (("android", android), ("ios", ios)):
    try:
        live = store()
        higher = number(live) > number(minimum[name])
    except (OSError, ValueError, LookupError, TypeError) as error:
        print(f"{name}: could not read the store ({type(error).__name__}: {error})")
        failed = True
        continue
    print(f"{name}: store {live}, minimum {minimum[name]}{' -> raised' if higher else ''}")
    if higher:
        minimum[name] = live
text = json.dumps(minimum, indent=2) + "\n"
if text != FILE.read_text():
    FILE.write_text(text)
sys.exit(failed)
