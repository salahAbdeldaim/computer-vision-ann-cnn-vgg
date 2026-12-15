"""Download Fashion-MNIST, the dataset used in both notebooks.

Usage:
    python scripts/download_data.py

Files land in data/ and are intentionally not committed to git.
In Google Colab the notebooks use keras.datasets, which downloads the
same data automatically, so this script is mainly for local inspection.
"""

import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

FASHION_FILES = [
    "train-images-idx3-ubyte.gz",
    "train-labels-idx1-ubyte.gz",
    "t10k-images-idx3-ubyte.gz",
    "t10k-labels-idx1-ubyte.gz",
]
FASHION_BASE = "https://storage.googleapis.com/tensorflow/tf-keras-datasets/"


def download(url: str, dest: pathlib.Path) -> None:
    if dest.exists() and dest.stat().st_size > 0:
        print(f"skip (exists): {dest.relative_to(ROOT)}")
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    print(f"downloading {url} -> {dest.relative_to(ROOT)}")
    urllib.request.urlretrieve(url, dest)
    print(f"done: {dest.stat().st_size / 1e6:.1f} MB")


def main() -> None:
    for name in FASHION_FILES:
        download(FASHION_BASE + name, DATA / "fashion-mnist" / name)


if __name__ == "__main__":
    main()
