"""Download a list of authorized direct image URLs using Python 3."""
import argparse
import shutil
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

EXTENSIONS = {"image/jpeg": ".jpg", "image/png": ".png", "image/webp": ".webp", "image/avif": ".avif", "image/gif": ".gif"}

def download(url, folder, index):
    parsed = urlsplit(url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        raise ValueError("Expected HTTP(S) image URL")
    with urlopen(Request(url, headers={"User-Agent": "ImageDownloader/1.0"}), timeout=30) as response:
        ext = EXTENSIONS.get(response.headers.get_content_type())
        if not ext:
            raise ValueError("Unsupported image content type")
        target = folder / f"{index:04d}{ext}"
        if target.exists():
            return target
        temp = target.with_suffix(target.suffix + ".part")
        try:
            with temp.open("wb") as stream:
                shutil.copyfileobj(response, stream)
            temp.replace(target)
        finally:
            temp.unlink(missing_ok=True)
        return target

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("urls", type=Path)
    parser.add_argument("--output", type=Path, default=Path("downloads"))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    urls = [line.strip() for line in args.urls.read_text(encoding="utf-8").splitlines() if line.strip()]
    for index, url in enumerate(urls, 1):
        print(download(url, args.output, index))

if __name__ == "__main__":
    main()
