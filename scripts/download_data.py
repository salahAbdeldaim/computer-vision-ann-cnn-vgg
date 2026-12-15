"""Download the datasets used in the notebooks.

Usage:
    python scripts/download_data.py           # Fashion-MNIST (both tasks)
    python scripts/download_data.py --cifar   # + CIFAR-10 (optional VGG extra)

Files land in data/ and are intentionally not committed to git.
In Google Colab the notebooks use keras.datasets, which downloads the
same data automatically, so this script is mainly for local inspection.
"""

import argparse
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
CIFAR_URL = "https://www.cs.toronto.edu/~kriz/cifar-10-python.tar.gz"


def download(url: str, dest: pathlib.Path) -> None:
    if dest.exists() and dest.stat().st_size > 0:
        print(f"skip (exists): {dest.relative_to(ROOT)}")
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    print(f"downloading {url} -> {dest.relative_to(ROOT)}")
    urllib.request.urlretrieve(url, dest)
    print(f"done: {dest.stat().st_size / 1e6:.1f} MB")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cifar", action="store_true",
                        help="also download CIFAR-10 for the optional VGG extra")
    args = parser.parse_args()

    for name in FASHION_FILES:
        download(FASHION_BASE + name, DATA / "fashion-mnist" / name)

    if args.cifar:
        download(CIFAR_URL, DATA / "cifar-10-python.tar.gz")


if __name__ == "__main__":
    main()
