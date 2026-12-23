import hashlib
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile
from . import WORK

URL = "https://archive.ics.uci.edu/static/public/447/condition+monitoring+of+hydraulic+systems.zip"
SHA = "24128aad2ee45eea7e6b63ebbd9992cdf25d0483a2cebefbfc13bc69079af1f2"


def verified(path):
    with Path(path).open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != SHA:
            raise ValueError("Unexpected archive content")
    return ZipFile(path)


def download():
    WORK.mkdir(exist_ok=True)
    path = WORK / "hydraulic.zip"
    if not path.exists():
        temp = path.with_suffix(".partial")
        with urlopen(URL, timeout=120) as response, temp.open("wb") as out:
            for _ in range(201):
                block = response.read(1024**2)
                if not block:
                    break
                out.write(block)
        with verified(temp):
            temp.replace(path)
    return path
